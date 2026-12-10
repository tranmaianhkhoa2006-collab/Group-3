#!/usr/bin/env python3
"""Tai tu dong PDF cho cac paper co status = INCLUDE.

Thu tu tim PDF cho moi paper:
  1. DOI/URL trong bang  -> Unpaywall, Semantic Scholar, OpenAlex, (ACM/doi.org truc tiep)
  2. Neu khong co DOI    -> tim theo TITLE (Semantic Scholar, OpenAlex, arXiv)

Cach dung:
  pip install requests pandas openpyxl
  python download_papers.py 02_after_screening_v1.csv --email ban@fpt.edu.vn
Tuy chon: --status INCLUDE --out papers_pdf --sheet v1_screening
Ket qua: thu muc papers_pdf/*.pdf + download_log.csv (paper nao that bai thi mo link thu cong).
"""
import argparse, re, sys, time, difflib
from pathlib import Path
import pandas as pd
import requests

UA = "Mozilla/5.0 (paper-downloader; mailto:{email})"


def load_table(path, sheet):
    p = Path(path)
    try:  # file .csv nhung that ra la .xlsx (nhu file cua ban) van doc duoc
        if p.read_bytes()[:2] == b"PK":
            return pd.read_excel(p, sheet_name=sheet or 0)
    except Exception:
        pass
    if p.suffix.lower() in (".xlsx", ".xls"):
        return pd.read_excel(p, sheet_name=sheet or 0)
    for enc in ("utf-8-sig", "cp1258", "latin-1"):
        try:
            return pd.read_csv(p, encoding=enc, sep=None, engine="python")
        except Exception:
            continue
    sys.exit("Khong doc duoc file")


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", str(s).lower()).strip()


def clean_doi(row):
    for col in ("doi", "url"):
        v = row.get(col)
        if isinstance(v, str):
            m = re.search(r"10\.\d{4,9}/[^\s\"<>]+", v)
            if m:
                return m.group(0).rstrip(".,;")
    return None


def get_json(s, url, **kw):
    try:
        r = s.get(url, timeout=25, **kw)
        if r.status_code == 200:
            return r.json()
    except Exception:
        pass
    return None


def pdf_from_unpaywall(s, doi, email):
    j = get_json(s, f"https://api.unpaywall.org/v2/{doi}", params={"email": email})
    if j:
        loc = j.get("best_oa_location") or {}
        return loc.get("url_for_pdf") or None


def pdf_from_s2(s, doi=None, title=None):
    fields = "title,openAccessPdf,externalIds"
    if doi:
        j = get_json(s, f"https://api.semanticscholar.org/graph/v1/paper/DOI:{doi}", params={"fields": fields})
        if j and j.get("openAccessPdf"):
            return j["openAccessPdf"].get("url")
    if title:
        j = get_json(s, "https://api.semanticscholar.org/graph/v1/paper/search",
                     params={"query": title, "limit": 5, "fields": fields})
        for p in (j or {}).get("data", []):
            if similar(p.get("title"), title) and p.get("openAccessPdf"):
                return p["openAccessPdf"].get("url")


def pdf_from_openalex(s, doi=None, title=None, email=""):
    if doi:
        j = get_json(s, f"https://api.openalex.org/works/doi:{doi}", params={"mailto": email})
        res = [j] if j else []
    else:
        j = get_json(s, "https://api.openalex.org/works",
                     params={"search": title, "per-page": 5, "mailto": email})
        res = [w for w in (j or {}).get("results", []) if similar(w.get("title"), title)]
    for w in res:
        loc = w.get("best_oa_location") or w.get("primary_location") or {}
        if loc.get("pdf_url"):
            return loc["pdf_url"]
        oa = w.get("open_access", {}).get("oa_url")
        if oa:
            return oa


def pdf_from_arxiv(s, title):
    try:
        r = s.get("http://export.arxiv.org/api/query",
                  params={"search_query": f'ti:"{title}"', "max_results": 3}, timeout=25)
        for m in re.finditer(r"<entry>.*?<id>(.*?)</id>.*?<title>(.*?)</title>", r.text, re.S):
            if similar(m.group(2), title):
                return m.group(1).replace("/abs/", "/pdf/") + ".pdf"
    except Exception:
        pass


def similar(a, b, th=0.9):
    return bool(a and b) and difflib.SequenceMatcher(None, norm(a), norm(b)).ratio() >= th


def try_download(s, url, dest):
    try:
        r = s.get(url, timeout=60, allow_redirects=True, stream=True)
        head = next(r.iter_content(5), b"")
        if r.status_code == 200 and head.startswith(b"%PDF"):
            with open(dest, "wb") as f:
                f.write(head)
                for chunk in r.iter_content(1 << 16):
                    f.write(chunk)
            return True
    except Exception:
        pass
    return False


def candidates(s, doi, title, email):
    """Sinh lan luot cac (nguon, url) ung vien."""
    if doi:
        yield "unpaywall", lambda: pdf_from_unpaywall(s, doi, email)
        yield "semanticscholar-doi", lambda: pdf_from_s2(s, doi=doi)
        yield "openalex-doi", lambda: pdf_from_openalex(s, doi=doi, email=email)
        yield "doi.org", lambda: f"https://doi.org/{doi}"
        if doi.startswith("10.1145/"):
            yield "acm-direct", lambda: f"https://dl.acm.org/doi/pdf/{doi}"
    # khong co DOI (hoac cac nguon tren that bai) -> theo title
    yield "semanticscholar-title", lambda: pdf_from_s2(s, title=title)
    yield "openalex-title", lambda: pdf_from_openalex(s, title=title, email=email)
    yield "arxiv-title", lambda: pdf_from_arxiv(s, title)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--email", required=True, help="Email (Unpaywall/OpenAlex yeu cau)")
    ap.add_argument("--status", default="INCLUDE")
    ap.add_argument("--status-col", default="v1_decision")
    ap.add_argument("--title-col", default="title")
    ap.add_argument("--id-col", default="record_id")
    ap.add_argument("--sheet", default=None)
    ap.add_argument("--out", default="papers_pdf")
    a = ap.parse_args()

    df = load_table(a.file, a.sheet)
    df = df[df[a.status_col].astype(str).str.strip().str.upper() == a.status.upper()]
    print(f"{len(df)} paper co {a.status_col} = {a.status}")
    out = Path(a.out); out.mkdir(exist_ok=True)
    s = requests.Session(); s.headers["User-Agent"] = UA.format(email=a.email)
    log = []
    for _, row in df.iterrows():
        rid, title = str(row.get(a.id_col, "")), str(row[a.title_col])
        doi = clean_doi(row)
        name = re.sub(r"[^\w\- ]", "", f"{rid}_{title}")[:100].strip() + ".pdf"
        dest = out / name
        status, src = "FAILED", ""
        if dest.exists():
            status, src = "OK", "da co"
        else:
            for label, fn in candidates(s, doi, title, a.email):
                url = fn()
                if url and try_download(s, url, dest):
                    status, src = "OK", f"{label}: {url}"
                    break
                time.sleep(0.3)
        link = f"https://doi.org/{doi}" if doi else ""
        print(f"[{status}] {rid} {title[:60]}")
        log.append({"record_id": rid, "title": title, "doi": doi, "status": status,
                    "source": src, "manual_link": link if status == "FAILED" else ""})
    pd.DataFrame(log).to_csv(out / "download_log.csv", index=False, encoding="utf-8-sig")
    ok = sum(l["status"] == "OK" for l in log)
    print(f"\nXong: {ok}/{len(log)} tai duoc. Xem {out/'download_log.csv'} de mo link thu cong cho paper that bai.")


if __name__ == "__main__":
    main()

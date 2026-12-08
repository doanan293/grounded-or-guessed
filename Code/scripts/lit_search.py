"""Repeatable literature search: hit counts of queries Q1-Q6 on arXiv and OpenAlex, and the identification ->
de-duplication -> cited flow for the LLM queries (Q2, Q3) → ../Reference/notes/search-counts.csv, search-flow.csv.

    python scripts/lit_search.py
arXiv: export.arxiv.org/api/query, abstract field. OpenAlex: title_and_abstract.search (indexes ACM, IEEE, Springer,
arXiv...). DBLP (bot check) and Semantic Scholar (rate limit without a key) refuse scripted queries, so they are not
counted. Screening itself was done by hand on titles and abstracts; this script only counts and matches against
../Paper/references.bib (by arXiv id, DOI or normalized title).
"""
import csv
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTES = ROOT.parent / "Reference" / "notes"
UA = {"User-Agent": "lit-search-script/1.0"}
LLM = '("large language model" OR LLM OR LLMs)'
QUERIES = {  # (arXiv abstract syntax, OpenAlex title_and_abstract syntax)
    "Q1": ('abs:"fault localization"', '"fault localization"'),
    "Q2": ('abs:"fault localization" AND (abs:"large language model" OR abs:LLM OR abs:LLMs)', f'"fault localization" AND {LLM}'),
    "Q3": ('abs:"bug localization" AND (abs:"large language model" OR abs:LLM OR abs:LLMs)', f'"bug localization" AND {LLM}'),
    "Q4": ('abs:"fault localization" AND (abs:benchmark OR abs:"label" OR abs:reproducibility OR abs:reproduction)',
           '"fault localization" AND (benchmark OR label OR reproducibility OR reproduction)'),
    "Q5": ('abs:"fault localization" AND abs:semantic', '"fault localization" AND semantic'),
    "Q6": ('abs:"plausible patch" OR abs:"patch overfitting" OR abs:"test overfitting"',
           '"plausible patch" OR "patch overfitting" OR "test overfitting"'),
}
ATOM = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/"}


def get(url: str) -> bytes:
    for wait in (0, 5, 30, 90):
        time.sleep(wait)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return r.read()
        except Exception:  # noqa: BLE001 - retry, then raise
            last = wait
    raise RuntimeError(f"failed after retries: {url} ({last})")


def arxiv(q: str, records: bool = False):
    out, start = [], 0
    while True:
        u = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"search_query": q, "start": start, "max_results": 200 if records else 1})
        root = ET.fromstring(get(u))
        total = int(root.find("o:totalResults", ATOM).text)
        if not records:
            return total
        for e in root.findall("a:entry", ATOM):
            out.append({"source": "arXiv", "arxiv": e.find("a:id", ATOM).text.rsplit("/", 1)[-1].split("v")[0],
                        "doi": "", "title": " ".join(e.find("a:title", ATOM).text.split())})
        start += 200
        if start >= total:
            return out
        time.sleep(3)


def openalex(q: str, records: bool = False):
    """Hit count, or every record (page-number paging: cursor paging needs an API key)."""
    out, page = [], 1
    while True:
        u = "https://api.openalex.org/works?" + urllib.parse.urlencode(
            {"filter": f"title_and_abstract.search:{q}", "per-page": 200 if records else 1, "page": page,
             "select": "id,doi,title,ids"})
        d = json.loads(get(u))
        if not records:
            return d["meta"]["count"]
        for w in d["results"]:
            ids = w.get("ids") or {}
            ax = re.search(r"(\d{4}\.\d{4,5})", json.dumps(ids) + (w.get("doi") or ""))
            out.append({"source": "OpenAlex", "arxiv": ax.group(1) if ax else "",
                        "doi": (w.get("doi") or "").replace("https://doi.org/", "").lower(), "title": w.get("title") or ""})
        if page * 200 >= d["meta"]["count"] or not d["results"]:
            return out
        page += 1
        time.sleep(2)


def norm(t: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())[:60]


def bib_entries() -> list[dict]:
    """One dict per entry of ../Paper/references.bib: key, arXiv ids, DOI, normalized title."""
    out = []
    for chunk in re.split(r"\n(?=@)", (ROOT.parent / "Paper" / "references.bib").read_text()):
        m = re.match(r"\s*@\w+\{([^,]+),(.*)", chunk, re.S)
        if not m:
            continue
        body = m.group(2)
        t = re.search(r"\btitle\s*=\s*\{((?:[^{}]|\{[^{}]*\})*)\}", body, re.I)
        d = re.search(r"\bdoi\s*=\s*\{([^}]+)\}", body, re.I)
        out.append({"key": m.group(1).strip(), "arxiv": set(re.findall(r"(\d{4}\.\d{4,5})", body)),
                    "doi": d.group(1).lower() if d else "", "title": norm(re.sub(r"[{}]", "", t.group(1))) if t else ""})
    return out


def match(r: dict, bib: list[dict]) -> str:
    for e in bib:
        if (r["arxiv"] and r["arxiv"] in e["arxiv"]) or (r["doi"] and r["doi"] == e["doi"]) or \
                (e["title"] and norm(r["title"]) == e["title"]):
            return e["key"]
    return ""


def main() -> None:
    day = time.strftime("%Y-%m-%d")
    rows = []
    for qid, (qa, qo) in QUERIES.items():
        rows.append({"query": qid, "arxiv": arxiv(qa), "openalex": openalex(qo), "date": day})
        print(rows[-1])
        time.sleep(3)
    with open(NOTES / "search-counts.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    recs = []
    for qid in ("Q2", "Q3"):
        recs += arxiv(QUERIES[qid][0], records=True) + openalex(QUERIES[qid][1], records=True)
    seen, uniq = set(), []
    for r in recs:  # one record per work: arXiv id, else DOI, else title
        keys = {k for k in (r["arxiv"] and "ax:" + r["arxiv"], r["doi"] and "doi:" + r["doi"], "t:" + norm(r["title"])) if k}
        if keys & seen:
            seen |= keys
            continue
        seen |= keys
        uniq.append(r)
    bib = bib_entries()
    keys = sorted({k for r in uniq if (k := match(r, bib))})
    flow = {"identified_arxiv": sum(r["source"] == "arXiv" for r in recs),
            "identified_openalex": sum(r["source"] == "OpenAlex" for r in recs),
            "unique": len(uniq), "cited": len(keys), "date": day}
    with open(NOTES / "search-flow.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(flow))
        w.writeheader(); w.writerow(flow)
    print(flow)
    print("  cited:", ", ".join(keys))


if __name__ == "__main__":
    main()

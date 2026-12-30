"""Collect papers citing a set of seed papers, from OpenAlex, INSPIRE and Semantic Scholar.

Usage: python citation_search.py OUTPUT.json [hidden-state | two-witness]
Papers are merged by arXiv number, DOI or normalised title.
"""
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

# arXiv number: (OpenAlex id, INSPIRE record)
SEED_SETS = {"hidden-state": {
    "2303.11314": ("W4387517353", 2644381),
    "2305.19978": ("W4386515489", 2664279),
    "1803.00022": ("W2793387999", 1658108),
}, "two-witness": {
    "1110.4107": ("W1934278462", 940534),
    "1211.0543": ("W2034292783", 1198067),
    "1707.04924": ("W2609618728", None),       # not in INSPIRE
    "2106.11677": ("W3173780510", 1869711),
    "2406.09685": ("W4399758777", 2798422),
    "1004.4626": ("W1884924588", 853167),
    "1509.06762": ("W2233433857", 1394509),
}}
SEEDS = SEED_SETS["hidden-state"]


def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return json.load(r)
        except (urllib.error.URLError, TimeoutError) as e:
            error = e
            if isinstance(e, urllib.error.HTTPError) and e.code < 500 and e.code != 429:
                break
            time.sleep(2 * 2**i)
    raise RuntimeError(f"{url}: {error}")


def openalex(seed):
    # Page numbers, because cursor paging returned HTTP 401 on the second page
    page, seen, total = 1, 0, 1
    while seen < total:
        d = get("https://api.openalex.org/works?" + urllib.parse.urlencode({
            "filter": f"cites:{SEEDS[seed][0]}", "per-page": 200, "page": page,
            "select": "title,publication_year,doi,locations,abstract_inverted_index"}))
        for w in d["results"]:
            words = sorted((p, t) for t, ps in (w["abstract_inverted_index"] or {}).items() for p in ps)
            urls = " ".join(str(x.get("landing_page_url")) for x in w["locations"])
            m = re.search(r"arxiv\.(?:org/abs/|)(\d{4}\.\d{4,5})", f"{urls} {w['doi']}", re.I)
            yield dict(title=w["title"], year=w["publication_year"], doi=w["doi"],
                       arxiv=m and m[1], abstract=" ".join(t for _, t in words))
        if not d["results"]:
            break
        page, seen, total = page + 1, seen + len(d["results"]), d["meta"]["count"]


def inspire(seed):
    if SEEDS[seed][1] is None:
        return
    url = "https://inspirehep.net/api/literature?" + urllib.parse.urlencode({
        "q": f"refersto:recid:{SEEDS[seed][1]}", "size": 250,
        "fields": "titles,abstracts,arxiv_eprints,dois,earliest_date"})
    while url:
        d = get(url)
        for h in d["hits"]["hits"]:
            m = h["metadata"]
            yield dict(title=m["titles"][0]["title"], year=int(m.get("earliest_date", "0")[:4]),
                       doi=m.get("dois", [{}])[0].get("value"),
                       arxiv=m.get("arxiv_eprints", [{}])[0].get("value"),
                       abstract=m.get("abstracts", [{}])[0].get("value", ""))
        url = d["links"].get("next")


def semantic_scholar(seed):
    offset = 0
    while offset is not None:
        d = get(f"https://api.semanticscholar.org/graph/v1/paper/arXiv:{seed}/citations"
                f"?fields=title,year,abstract,externalIds&limit=500&offset={offset}")
        for x in d["data"]:
            p = x["citingPaper"]
            ids = p.get("externalIds") or {}
            yield dict(title=p["title"], year=p["year"], doi=ids.get("DOI"),
                       arxiv=ids.get("ArXiv"), abstract=p["abstract"] or "")
        offset = d.get("next")


def collect(source):
    results = []
    for seed in SEEDS:
        try:
            results.append((seed, list(source(seed)), None))
        except RuntimeError as e:
            results.append((seed, [], e))
    return source, results


def main(path):
    papers, index = [], {}
    # One thread per source, so each service sees one request at a time
    with ThreadPoolExecutor() as pool:
        jobs = list(pool.map(collect, (openalex, inspire, semantic_scholar)))
    for source, results in jobs:
        for seed, found, e in results:
            if e:
                print(f"{source.__name__} {seed}: FAILED {e}")
                continue
            print(f"{source.__name__} {seed}: {len(found)}")
            for f in found:
                doi = re.sub(r"^https?://doi.org/", "", (f["doi"] or "").lower())
                title = re.sub(r"<[^>]+>|[\W_]+", "", (f["title"] or "").lower())
                keys = [k for k in (f["arxiv"], doi, title) if k]
                p = next((index[k] for k in keys if k in index), None)
                if p is None:
                    p = dict(f, doi=doi, cites=[], sources=[])
                    papers.append(p)
                for k in keys:
                    index[k] = p
                for k in ("arxiv", "doi", "abstract", "year", "title"):
                    p[k] = p[k] or f[k]
                p["cites"] = sorted({*p["cites"], seed})
                p["sources"] = sorted({*p["sources"], source.__name__})
    papers.sort(key=lambda p: (-(p["year"] or 0), p["title"] or ""))
    with open(path, "w") as out:
        json.dump(papers, out, indent=1, ensure_ascii=False)
    print(f"unique: {len(papers)}; without abstract: {sum(not p['abstract'] for p in papers)}")


if __name__ == "__main__":
    if len(sys.argv) > 2:
        SEEDS = SEED_SETS[sys.argv[2]]
    main(sys.argv[1])

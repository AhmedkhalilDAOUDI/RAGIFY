"""Fetch bibliographic metadata from Semantic Scholar (by arXiv id or DOI) and write verified records.

Usage: python scripts/research/verify_references.py ids.txt out.json
ids.txt lines: <key> <ARXIV:xxxx|DOI:xxxx> <category>
"""
import json, sys, time, urllib.request, urllib.error

FIELDS = "title,authors,year,venue,publicationVenue,externalIds,publicationDate,isOpenAccess,openAccessPdf,publicationTypes,journal"

def fetch(pid):
    url = f"https://api.semanticscholar.org/graph/v1/paper/{pid}?fields={FIELDS}"
    for attempt in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-bib-check"}), timeout=30) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(5 * (attempt + 1)); continue
            return {"error": e.code}
    return {"error": "rate-limited"}

out = {}
for line in open(sys.argv[1]):
    if not line.strip() or line.startswith("#"):
        continue
    key, pid, cat = line.split()[:3]
    rec = fetch(pid); rec["_id"] = pid; rec["_category"] = cat
    out[key] = rec
    print(key, "ERR" if "error" in rec else f"{rec.get('year')} | {rec.get('venue') or '-'} | {rec.get('title')}", flush=True)
    time.sleep(1.2)
json.dump(out, open(sys.argv[2], "w"), indent=1, ensure_ascii=False)

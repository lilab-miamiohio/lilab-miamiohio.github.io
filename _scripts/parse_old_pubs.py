"""One-time: parse the old Weebly publication list into _data/publications.yml."""
import re, sys, yaml
txt = open(sys.argv[1], encoding="utf-8").read().replace("​", "")
rows = [r.split("|")[1].strip() for r in txt.splitlines() if r.startswith("|") and r.count("|") >= 2]
entries, cur = [], None
for r in rows:
    m = re.match(r"^(\d+)\.\s+(.*)", r)
    if m:
        cur = {"n": int(m.group(1)), "text": m.group(2)}; entries.append(cur)
    elif cur and r.startswith("DOI"):
        d = re.sub(r"^DOI:?\s*", "", r).strip()
        d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
        cur["doi"] = d
    elif cur and r and "co-first" not in r and not r.startswith("Picture"):
        cur["text"] += " " + r
out = []
for e in sorted(entries, key=lambda e: -e["n"]):
    t = re.sub(r"\s+", " ", e["text"]).strip()
    y = re.search(r"\((\d{4})\)", t)
    out.append({"year": int(y.group(1)) if y else None, "citation": t, "doi": e.get("doi")})
yaml.safe_dump(out, open(sys.argv[2], "w", encoding="utf-8"), allow_unicode=True, sort_keys=False, width=1000)
print(len(out), "entries")

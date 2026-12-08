"""Generate publications.qmd from _data/publications.yml.
Edit the YAML (add new papers at the top), then rerun: python3 -I _scripts/build_pubs.py"""
import re, yaml, itertools, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
pubs = yaml.safe_load(open(root / "_data/publications.yml", encoding="utf-8"))
lab = yaml.safe_load(open(root / "_data/lab_members.yml", encoding="utf-8")) or []
pi_pat = r"(?<![\w-])(Li Z|Z Li|Li, Z\.)(?![\w-])"
def fmt(c):
    c = c.replace("*", "\\*")
    c = re.sub(pi_pat, r"**\1**", c)
    for name in lab:  # trainees: underlined
        c = c.replace(name, f"[{name}]{{.trainee}}")
    c = re.sub(r"\(\d{4}\)\s*", "", c, count=1)
    return c
lines = ["---", 'title: "Publications"',
         'description: "Peer-reviewed articles from the Li Lab and from Zheng Li\'s earlier work."', "---", "",
         "::: {.pub-legend}",
         "**Bold** = Zheng Li · [Underlined]{.trainee} = Li Lab trainee · \\* = co-first or co-corresponding author  ",
         "Full citation metrics: [Google Scholar](https://scholar.google.com/citations?user=swxjYzsAAAAJ&hl=en)",
         ":::", ""]
n = len(pubs)
for year, group in itertools.groupby(pubs, key=lambda p: p.get("year") or "Book chapters"):
    lines += [f"## {year}", "", '::: {.pub-list}']
    for p in group:
        doi = f' [DOI](https://doi.org/{p["doi"]}){{.pub-doi}}' if p.get("doi") else ""
        tag = f' [{p["tag"]}]{{.pub-tag}}' if p.get("tag") else ""
        entry = f"[{n}]{{.pub-num}} {fmt(p['citation'])}{doi}{tag}"
        if p.get("cover"):
            alt = p.get("cover_alt", "Journal cover")
            entry = (f"::: {{.pub-entry}}\n![]({p['cover']}){{.pub-cover fig-alt=\"{alt} featuring this paper.\"}} "
                     f"{entry}\n:::")
        lines.append(entry + "\n")
        n -= 1
    lines += [":::", ""]
other_path = root / "_data/other_pubs.yml"
other = yaml.safe_load(open(other_path, encoding="utf-8")) if other_path.exists() else []
if other:
    lines += ["## Preprints & other", "", '::: {.pub-list}']
    for p in other:
        doi = f' [DOI](https://doi.org/{p["doi"]}){{.pub-doi}}' if p.get("doi") else ""
        tag = f' [{p["tag"]}]{{.pub-tag}}' if p.get("tag") else ""
        lines.append(f"{fmt(p['citation'])}{doi}{tag}\n")
    lines += [":::", ""]
(root / "publications.qmd").write_text("\n".join(lines), encoding="utf-8")
print("wrote publications.qmd")

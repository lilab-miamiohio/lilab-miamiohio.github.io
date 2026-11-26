# Li Lab website (draft)

Built with [Quarto](https://quarto.org). Each page is a `.qmd` text file.

## Preview locally (Lucanus)
    ~/.local/opt/quarto-1.6.40/bin/quarto preview      # opens a live preview in the browser

## Common edits
| Task | Edit |
|---|---|
| Add news | top of `_news_latest.qmd` (homepage shows it) |
| Add a paper | top of `_data/publications.yml`, then `python3 -I _scripts/build_pubs.py` |
| Highlight a trainee in author lists | add their name as written (e.g. `Islam M`) to `_data/lab_members.yml`, rebuild pubs |
| Add a person | copy a `.person` block in `people.qmd`; photo in `images/people/` |
| Draft notes | yellow `.todo` boxes; delete each once filled in |

## Publish (once hosting is chosen)
1. Create a GitHub repo (e.g. in a lab organization) and push this folder (`main` branch).
2. Repo Settings → Pages → Source: **GitHub Actions**. `.github/workflows/publish.yml` builds and deploys on every push.
3. Custom domain: Settings → Pages → Custom domain; add the DNS records GitHub lists; tick "Enforce HTTPS".
4. Set `site-url` in `_quarto.yml` to the final address.

`_src/` holds a snapshot of the old Weebly site (not published).

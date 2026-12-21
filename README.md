# Who trusts each top news brand in five European countries

An interactive on trust in news brands in the UK, Spain, France, Germany and Italy, 2019–2026, and how much trust divides people by political leaning, education, age and use of the brand. Built with D3 from Reuters Institute Digital News Report survey data.

**Live page:** see the repository's GitHub Pages URL (Settings → Pages).

## Deep links

`?country=spain&view=education` — countries: `uk`, `spain`, `france`, `germany`, `italy`; views: `politics`, `education`, `age`, `use`. Add `#pb`, `#print` or `#digital` to jump to a section.

## Files

- `index.html` — the built, self-contained page (this is what GitHub Pages serves).
- `src/template.html` — page template; `src/data.json` — aggregated brand-level results (percentages and unweighted n by group and year); `src/hero.jpg`; `src/d3.v7.min.js` (D3 v7, ISC licence).
- `build.py` — `python3 build.py` regenerates `index.html` from `src/`.

## Data and method

Source: Reuters Institute Digital News Report 2019–2026. Trust is the share answering 6–10 on a 0–10 scale among people who have heard of the brand. Group results come from the survey's respondent-level files, which are not included here; only aggregated results are. Group totals match the published country tables. Government periods are compiled from public records and not independently verified.

Fonts load from Google Fonts. This is a work in progress.

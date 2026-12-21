# Who trusts each top news brand in five European countries

An interactive on trust in news brands in the UK, Spain, France, Germany and Italy, 2019–2026, and how much trust divides people by political leaning, education, age and use of the brand. Built with D3 from Reuters Institute Digital News Report survey data.

**Live page:** see the repository's GitHub Pages URL (Settings → Pages).

## Deep links

`?country=spain&view=education` — countries: `uk`, `spain`, `france`, `germany`, `italy`; views: `politics`, `education`, `age`, `use`. Optional, for the main chart: `year=2022`, `sort=gap|change|trust`, `layout=ranked|type`, `brand=BBC News` (opens that brand's trends). Example: `?country=uk&view=age&year=2022&sort=change&brand=BBC%20News`. The address bar updates as you change the page, and "Copy link to this view" copies it. Add `#pb`, `#print` or `#digital` to jump to a section.

## Data and tables

"Download all the data (CSV)" gives every brand, market, year and group in long format (percent trust, neither, don't trust, unweighted n, weighted base). Each chart also has "View data as a table" with the current selection and its own CSV download.

## Files

- `index.html` — the built, self-contained page (this is what GitHub Pages serves).
- `src/template.html` — page template; `src/data.json` — aggregated brand-level results (percentages and unweighted n by group and year); `src/hero.jpg`; `src/d3.v7.min.js` (D3 v7, ISC licence).
- `build.py` — `python3 build.py` regenerates `index.html` from `src/`.

## Data and method

Source: Reuters Institute Digital News Report 2019–2026. Trust is the share answering 6–10 on a 0–10 scale among people who have heard of the brand. Group results come from the survey's respondent-level files, which are not included here; only aggregated results are. Group totals match the published country tables. Government periods are compiled from public records and not independently verified.

## Licence

CC BY 4.0 for the content of this repository; see `LICENSE`. D3 is ISC-licensed.

Fonts load from Google Fonts. This is an experimental page produced by Eduardo Suárez with Claude Sonnet 5.5 using Reuters Institute Digital News Report data; it is not an official Reuters Institute publication. Work in progress.

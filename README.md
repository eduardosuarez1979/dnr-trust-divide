# Who trusts every top news brand in 25 countries

An interactive on trust in news brands in Argentina, Australia, Austria, Belgium (Flemish and French-speaking samples), Brazil, Canada (English- and French-speaking samples shown separately), the Czech Republic, Denmark, Finland, France, Germany, Ireland, Italy, Japan, Mexico, the Netherlands, Norway, Poland, Portugal, South Korea, Spain, Sweden, Switzerland (German- and French-speaking samples), the UK and the US, 2018–2026, and how much trust divides people by political leaning, education, age and use of the brand. Built with D3 from Reuters Institute Digital News Report survey data.

**Live page:** see the repository's GitHub Pages URL (Settings → Pages).

## Deep links

`?country=spain&view=education` — countries: `uk`, `spain`, `france`, `germany`, `italy`, `netherlands`, `poland`, `portugal`, `sweden`, `finland`, `us`, `australia`, `norway`, `denmark`, `austria`, `argentina`, `brazil`, `canada (english)`, `canada (french)`, `japan`, `mexico`, `south korea`, `belgium (flemish)`, `belgium (french)`, `czech republic`, `ireland`, `switzerland (german)`, `switzerland (french)` (spaces written as `%20`); views: `politics`, `education`, `age`, `use`. Optional, for the main chart: `year=2022`, `sort=gap|change|trust`, `brand=BBC News` (opens that brand's trends). Example: `?country=uk&view=age&year=2022&sort=change&brand=BBC%20News`. The address bar updates as you change the page, and "Copy link to this view" copies it. Add `#pb`, `#print` or `#digital` to jump to a section.

## Data and tables

"Download all the data (CSV)" gives every brand, market, year and group in long format (percent trust, neither, don't trust, unweighted n, weighted base). Each chart also has "View data as a table" with the current selection and its own CSV download.

## Files

- `index.html` — the built, self-contained page (this is what GitHub Pages serves).
- `src/template.html` — page template; `src/data.json` — aggregated brand-level results (percentages and unweighted n by group and year); `src/hero.jpg`; `src/d3.v7.min.js` (D3 v7, ISC licence).
- `src/index.json` — aggregated scores for the News Brand Trust Divide Index: the average left–right trust gap per country and year, with the margin of error on the change from 2018–19 to 2025–26.
- `build.py` — `python3 build.py` regenerates `index.html` from `src/`.

## Data and method

Source: Reuters Institute Digital News Report 2018–2026. Trust is the share answering 6–10 on a 0–10 scale among people who have heard of the brand. Group results come from the survey's respondent-level files, which are not included here; only aggregated results are. Political leaning, education and their groups follow the Digital News Report interactive. Main source (TV or social media) follows the “Net TV” and “Social media” groups in the report’s tables. Totals were checked against the published country tables (for the Netherlands, Poland, Portugal, Sweden, Finland, the US, Australia, Norway, Denmark, Austria, Japan, South Korea, Canada, Brazil, Mexico, Argentina, Belgium, the Czech Republic, Ireland and Switzerland, for 2018 and 2026 only; for Canada, the national sample). Government periods are compiled from public records and not independently verified.

## Licence

CC BY 4.0 for the content of this repository; see `LICENSE`. D3 is ISC-licensed.

Fonts load from Google Fonts. This is an experimental page produced by Eduardo Suárez with Claude Sonnet 5.5 using Reuters Institute Digital News Report data; it is not an official Reuters Institute publication. Work in progress.

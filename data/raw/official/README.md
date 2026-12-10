# Official source files (unmodified)

These are the original files as downloaded from each publisher. They are never edited; every
processed value in `data/processed/` is derived from them or, where no raw table exists (PwC),
from the cited public release. `SHA256SUMS` records each file's checksum and is enforced by
`tests/test_source_reconciliation.py::test_raw_files_match_published_checksums`.
`.gitattributes` disables end-of-line conversion here so the committed bytes stay identical.

| Folder | Publication | Publisher | Used for |
|---|---|---|---|
| `BIST_2026/` | AI Adoption Survey 2026, data tables | DSIT | Employer-reported outcomes (Tables 3, 60, 65, 67, 68, 78) |
| `BIST_2025/` | AI Adoption Survey 2025, data tables (V5) | DSIT | Year-on-year context only (provisional comparability) |
| `ONS_2023_2026/` | Artificial intelligence in UK businesses: 2023 to 2026, chart downloads (Figures 1, 2, 3, 5, 7, 8, 11, 12) | ONS | Adoption trend, intensity, sector, purpose, headcount and training measures |
| `UKBDS_2026/` | UK Business Data Survey 2026, tables (with and without confidence limits) | DSIT | AI-policy status (Table 49) |
| `BoE_January_2026/` | Decision Maker Panel data, January 2026 (monthly and quarterly) | Bank of England | Macroeconomic context only; not used as AI outcome evidence |

Source URLs, publication dates and populations are in `documentation/SOURCE_REGISTER.csv`.

## Licence and attribution

ONS and DSIT material is Crown copyright, reused under the
[Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
Bank of England Decision Maker Panel data © Bank of England, reproduced for non-commercial
research with attribution. Check each publisher's current terms before any further reuse.

PwC *Hopes and Fears 2026* figures come from the public UK press release; no PwC raw table
is redistributed here.

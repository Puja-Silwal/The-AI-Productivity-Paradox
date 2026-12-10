# The AI Productivity Dividend

COM7203 Data Science and Visualisation — Assessment 2.

> **Research question.** To what extent do AI-driven productivity gains in UK organisations
> translate into benefits for employees as well as employers?

The project treats three things as separate evidence dimensions that must not be substituted
for one another: **organisational value creation** (employer surveys), **employee experience**
(a worker survey), and **employee value sharing** (for which no direct, common-population
measure exists). Its central finding is that the first two are described by the available
evidence and the third is an evidence gap.

## Methodological safeguards

These are enforced in code and tests, not only stated:

- **No joining of independent surveys.** ONS, DSIT BIST, DSIT UKBDS and PwC are different
  populations; each table, chart and dashboard view draws on one source only.
- **Descriptive, not causal.** Percentages and conditional means are reported as published. No
  regression, correlation, significance test or causal model is fitted.
- **No productivity-dividend score**, and no subtraction of one survey's percentage from another's.
- **No invented denominators or national estimates.** Missing item bases stay missing;
  suppressed cells stay missing (never zero).
- **Source-specific denominators and caveats** travel with every value (`population`,
  `denominator`/`unweighted_base`, `status`, `caveat` columns) and appear on every chart.

## Repository layout

```
data/raw/official/      Unmodified official downloads + SHA256SUMS + provenance/licence README
data/processed/         Validated source-specific tables (one per survey)
src/                    Analysis pipeline (run as modules: python -m src.<name>)
  common.py             Shared paths and parsing helpers (used by scripts, notebook, dashboard)
  stage5_execute.py     Validated copies, V-series charts, canonical evidence map
  complete_analysis.py  ONS extraction tables, C01–C12 charts, chart catalogue
  paper_figures.py      Verifies/re-embeds the paper's 8 figures; checks DOCX integrity
  regenerate_missing_paper_figures.ps1   Renders paper Figures 3, 4, 6, 7, 8 (Windows)
notebooks/              COM7203_Complete_Data_Analysis.ipynb — the analytical narrative
dashboard/              Five-page Plotly Dash application (+ tests)
outputs/tables/         Derived tables      outputs/charts/  Generated figures
paper/                  COM7203_Assessment2_80Plus_Final.docx (authoritative) + .md/.txt
documentation/          Methodology, source register, metric dictionary, audit records
tests/                  Source reconciliation, pipeline, reproducibility and paper tests
```

## Installation

Python 3.11+ (developed and tested on 3.13.17, Windows 10).

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt        # runtime
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt    # + tests, lint, audit
```

(macOS/Linux: use `.venv/bin/python`.)

## Data sources

| Source | Unit of analysis | Role | Status |
|---|---|---|---|
| ONS, *AI in UK businesses: 2023 to 2026* (BICS) | Businesses, 10+ employees; 12 repeated cross-sectional waves | Adoption trend and context | Reconciled to raw CSVs |
| DSIT AI Adoption Survey 2026 (BIST) | 3,503 business interviews | Employer-reported value | Reconciled to raw ODS tables |
| DSIT UK Business Data Survey 2026, Table 49 | AI-using businesses (base 1,870) | AI-policy conditions | Reconciled to raw ODS |
| PwC UK *Hopes and Fears* 2026 | 2,023 UK workers | Employee experience | Public release; item bases unpublished (provisional) |
| Bank of England DMP, Jan 2026 | DMP businesses | Macro context only | Not used as AI evidence |

Full URLs, dates and populations: `documentation/SOURCE_REGISTER.csv`. Variable definitions:
`documentation/METRIC_DICTIONARY.csv`.

## Reproducing every output

Run from the project root, in order:

```powershell
$py = ".\.venv\Scripts\python.exe"
& $py -m src.stage5_execute          # validated copies, V-series charts, evidence map
& $py -m src.complete_analysis       # ONS tables, C01–C12 charts (PNG + SVG), catalogue
& $py -m jupyter nbconvert --to notebook --execute --inplace notebooks/COM7203_Complete_Data_Analysis.ipynb
& $py -m dashboard.export_figures    # static dashboard exports (PNG 200 dpi + SVG)
powershell -File src/regenerate_missing_paper_figures.ps1   # paper Figures 3, 4, 6, 7, 8 (Windows only)
& $py -m src.paper_figures           # confirm all 8 paper figures match their generators
```

All generators are deterministic: re-running them reproduces the committed charts and tables
byte-for-byte (enforced by `tests/test_reproducibility.py`).

### Paper figures

| Paper | Generated file | Generator |
|---|---|---|
| Figure 1 | `outputs/charts/notebook/N01_ONS_adoption_trend.png` | notebook |
| Figure 2 | `outputs/charts/notebook/N03_BIST_value_cost.png` | notebook |
| Figures 3, 4, 6, 7, 8 | `outputs/charts/paper_restored/R0*.png` | `src/regenerate_missing_paper_figures.ps1` |
| Figure 5 | `outputs/charts/notebook/N05_UKBDS_policy.png` | notebook |

`python -m src.paper_figures` exits non-zero if any embedded image differs from its generated
file or if the DOCX has structural defects; `--embed` copies regenerated images into the paper
(same pixel size only), `--repair` fixes namespace or aspect-ratio defects without changing text.

## Dashboard

```powershell
.\.venv\Scripts\python.exe -m dashboard.app      # http://127.0.0.1:8050
```

Set `COM7203_DASH_HOST` / `COM7203_DASH_PORT` to change the address. Five pages:

1. **Adoption**: all 12 ONS waves, with a wave filter and summary cards computed from the data.
2. **Employer value**: BIST outcomes, each labelled with its question code.
3. **Employee experience**: PwC items coloured by the population each describes.
4. **Conditions**: UKBDS policy status; the small-business subgroup is optional and visually separate. BIST constraints sit in their own chart.
5. **Evidence map**: the qualitative map, with no score.

Hover shows population, base and validation status. The chart toolbar exports SVG.

## Testing and quality checks

```powershell
.\.venv\Scripts\python.exe -m pytest                       # full suite (~2 min)
.\.venv\Scripts\python.exe -m pytest -m "not slow"         # fast subset (no ODS parsing / notebook run)
.\.venv\Scripts\python.exe -m pytest --cov                 # with coverage
.\.venv\Scripts\ruff.exe check dashboard src/common.py src/complete_analysis.py src/stage5_execute.py src/paper_figures.py tests
```

The suite checks:

- every `verified` BIST, ONS and UKBDS value against the exact row of the raw source table;
- raw-file checksums;
- dashboard validation, filters, navigation and live HTTP serving;
- notebook execution from a fresh kernel;
- byte-stable regeneration of the outputs;
- the paper's figure provenance and Word compatibility.

Results are in `documentation/TECHNICAL_QA_REPORT.md`.

## Known limitations

- Aggregate published tables only; no respondent-level microdata, so no inferential statistics or confidence intervals beyond those published (UKBDS provides them separately).
- Employer and employee surveys are independent populations and cannot be linked; employee value sharing is not directly measured by any source.
- PwC item-level denominators are not published; those items are `provisional`.
- ONS waves are repeated cross-sections, not a panel; change across waves is descriptive.
- BIST's 32% adoption headline cannot be reproduced from Table 3 (29% adopted + 5% adopting) and is `provisional`; it is not used as a finding.
- Paper Figures 3, 4, 6, 7 and 8 are rendered by a Windows PowerShell/System.Drawing script; the other generators are cross-platform.
- The Power BI project under `powerbi/` is a local presentation artefact; it is not in this repository and uses machine-specific absolute paths.

## Use of the data

Official data are Crown copyright (OGL v3.0) or © Bank of England; see
`data/raw/official/README.md`. Do not commit `.venv`, caches, credentials or private/student
source material (see `.gitignore`).

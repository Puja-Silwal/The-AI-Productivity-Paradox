# Technical QA report — 10 December 2026

Scope: the Python pipeline, notebook, dashboard, processed data, generated charts and the final
paper DOCX. Every result below was produced by running the stated command on Windows 10, Python
3.13.17, in the project `.venv`. Nothing is reported as passing unless it was executed.

## 1. Defects found and fixed

| # | Area | Defect | Fix | Guarding test |
|---|---|---|---|---|
| 1 | Paper | The final DOCX would not open in Microsoft Word (every committed version). Two Appendix A paragraphs were `<ns5:p>` in an invalid namespace. | `src/paper_figures.py --repair`; text verified identical | `tests/test_paper.py` |
| 2 | Paper | Figures 3, 4, 6, 7 and 8 were displayed 16% taller than their pixels (aspect 1.333 vs 1.544). | Heights corrected, width kept | `tests/test_paper.py` |
| 3 | Paper/notebook | Figure 1 axis showed literal `<br>` HTML from the ONS CSV and had no zero baseline. | Shared `clean_ons_period`; N01 re-embedded at the same pixel size | `tests/test_common_and_pipeline.py` |
| 4 | Notebook | N07–N12 exported as blank PNGs because `plt.show()` ran before `plt.savefig()`. | Save before show | `tests/test_reproducibility.py` |
| 5 | Pipeline | `stage5_execute.py` read ONS Figure 1 with a fixed `header=8`, silently dropping the first 2 of 12 waves (V01 chart; trend table when run last). | Uses the shared parser | `dashboard/tests/test_dashboard.py` |
| 6 | Dashboard | The adoption page drew 2 of 12 ONS waves as a straight line and reported "2 published waves". | Full 12-wave series in time order | `test_adoption_chart_uses_every_wave_in_time_order` |
| 7 | Dashboard | After any filter change, bar labels became raw metric IDs and the caveat text changed. | One `BarSpec` drives both first render and callbacks | `test_filter_callback_matches_initial_render` |
| 8 | Dashboard | PwC items from 5 populations, and a UKBDS small-firm subgroup, were drawn as one undifferentiated distribution. | Coloured and grouped by population; legend says "separate bases"; subgroup off by default | `test_metric_bars_colour_by_population…`, `test_conditions_default_excludes…` |
| 9 | Data | `BIST26_ADOPTION` (32%) marked `verified`, but ODS Table 3 gives 29% adopted + 5% adopting (the paper already treated it as provisional). | Status `provisional`, caveat cites Table 3 | `test_bist_headline_adoption_is_not_marked_verified` |
| 10 | Data | `ONS_SECTOR_INFO_COMM` stored as 58.0; raw components sum to 58.3 (28.1 + 30.2). | 58.3, transformation documented | `test_ons_values_match_chart_downloads` |
| 11 | Data | `ONS_PURPOSE_OPERATIONS` (63.8%) labelled "10+ employee" businesses; it is the 250+ size band only. | Population corrected | same |
| 12 | Data | `ONS_TRAINING_GENERAL` (11%) marked `verified` but absent from the acquired CSV (bulletin-text figure). | Status `provisional` | `test_ons_unreproducible_value_is_provisional` |
| 13 | Data | BoE growth rates (−0.6%) carried unit `percent`, failing the 0–100 share check. | Unit `percent_change` | `test_all_approved_processed_tables_pass_validation` |
| 14 | Consistency | Two different evidence maps (5 rows for dashboard/Power BI, 4 hard-coded rows for C12). | C12 reads the canonical map | `test_evidence_map_is_single_source_of_truth` |
| 15 | Reproducibility | Raw data, chart catalogue and spreadsheet inventory were not in the repository, so tests and the notebook failed on a clean clone. | Raw official files committed with `SHA256SUMS`, `.gitattributes` keeps bytes exact | `test_raw_files_match_published_checksums` |
| 16 | Privacy | Saved notebook outputs contained the local Windows user path. | Prints folder name only; ragged-row pandas deprecation fixed | manual check (0 occurrences) |

None of these changes alters a finding stated in the paper. The paper does not cite the corrected
values (rows 9–13), and its text is unchanged.

## 2. Source reconciliation

`tests/test_source_reconciliation.py` re-derives each `verified` value from the raw file:

- **BIST 2026 (ODS):** 71% and 60% from Table 65 (D1); 50% from Table 68 (D5, "Summary: Increase"); 24% from Table 67 (2% + 22% reduced); 64% from Table 67; 67% and 56% from Table 60 (C2); 71% from Table 78 (F1).
- **ONS (CSV):** both trend endpoints (11.9%, 34.9%), mean technologies (1.59), sector totals, purpose (250+ band), conditional headcount (63.1%, 6.2%) and training by barrier (62.0%).
- **UKBDS Table 49 (ODS):** 5%, 12%, 82% (base 1,870) and the small-business 17% (base 350). "Don't know" (0.8%) is excluded, which is why the categories sum to 99%.

A mutation check confirmed the tests fail on the previously committed processed files (4 failures).

## 3. Commands and results

| Command | Result |
|---|---|
| `python -m pytest` | **78 passed**, 0 failed, 0 skipped (2 min 23 s) |
| `python -m pytest -m "not slow"` | 61 passed, 17 deselected (9 s) |
| `python -m pytest --cov` | 95–100% on `dashboard/*`, `src/common.py`, `src/complete_analysis.py`, `src/stage5_execute.py`; 79% `src/paper_figures.py` (CLI branches); 84–86% `src/data_inspection.py`, `src/data_validation.py` (`main()` entry points). Overall 77% of measured files, including uncommitted one-off stage scripts |
| `ruff check dashboard src/{common,complete_analysis,stage5_execute,paper_figures,data_validation,data_inspection}.py tests` | All checks passed |
| `pip-audit -r requirements.txt` | No known vulnerabilities |
| `pip-audit` (full environment, incl. transitive) | No known vulnerabilities |
| `jupyter nbconvert --execute` (notebook) | 0 errors, 0 warnings in outputs; 11 non-blank exports |
| `python -m src.paper_figures` | 8/8 embedded figures byte-identical to generators; 0 integrity problems |
| Microsoft Word (COM automation) | Opens final DOCX: 30 pages, 5,727 words, 8 inline figures, aspect ratios preserved |
| `python -m dashboard.app` + HTTP callback requests | `/`, layout, dependencies and CSS return 200. All 5 pages render, navigation marks the active page, unknown pages fall back to Adoption, and filters (subset and cleared) return correct figures |
| Headless Edge screenshots | Adoption, employee and conditions views inspected visually |
| `regenerate_missing_paper_figures.ps1` | Re-run output byte-identical to committed R03–R08 |

## 4. Environment limitations

- `pip-audit` fails on this machine with an SSL chain error unless the OS trust store is
  injected (`truststore`, now in `requirements-dev.txt`). The audit ran with
  `truststore.inject_into_ssl()`.
- PDF page rendering (poppler) is not installed. The paper was verified through Word itself and
  by geometric checks of image extents, not by page images.
- Paper Figures 3, 4, 6, 7 and 8 depend on Windows System.Drawing. Their committed PNGs are
  verified by hash on any platform.
- The Power BI project (`powerbi/`, not in the repository) was not opened in Power BI Desktop in
  this pass. It uses absolute local paths.
- Plotly static-image export (kaleido) is not installed. Dashboard static exports use matplotlib,
  and the in-app toolbar exports SVG.

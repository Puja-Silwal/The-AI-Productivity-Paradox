# Figure verification report

**Version:** `paper/COM7203_Assessment2_Final_Submission.docx` / `.pdf` (15 pages).

**Date:** 10 December 2026.

## Production chain

1. `python -m src.paper_charts` writes seven PNGs to `outputs/charts/paper/`.
   - Every figure uses one shared style: a blue/orange/grey palette, recessive grids, direct value labels, and no chart-junk.
   - The images no longer contain "Figure N01/N03/…" titles. Numbering and captions are now in the document only.
   - Output is deterministic (fixed DPI, no software metadata). `tests/test_paper_evidence.py` regenerates every chart and checks each one against the committed file byte for byte.
   - The style is applied with `matplotlib.rc_context`. A regression test confirms that global `rcParams` are left untouched. Before this fix, a leaked style changed the legacy C01–C12 charts during the test run.
2. `python -m src.build_paper` places the PNGs inline. Each is 6.0 in wide at its true aspect ratio, kept with its caption, and the caption sits below the figure.
3. `python -m src.paper_figures` checks `word/media/figure1..7.png` in the DOCX against the generator output, byte for byte. Result: **7/7 OK, integrity clean.**

## Figure-by-figure check

| Fig. | File | Data | Page | Checks |
|---|---|---|---:|---|
| 1 | P01_ONS_adoption_trend.png | ONS Figure 1, 12 waves | 7 | The line is labelled at both ends (11.9 and 34.9). The y-axis starts at 0. Wave labels are on two lines and do not overlap. |
| 2 | P02_BIST_reported_impacts.png | BIST Tables 65 (a) and 68 (b) | 7 | Panel (a) highlights productivity and staff retention/wellbeing, the same-base contrast. Panel (b) splits "increase" into <10%, 10–19% and ≥20%. Both panels share base n = 1,224. |
| 3 | P03_PwC_employee_experience.png | PwC release | 8 | Benefit and demand items are told apart by colour. The caption states that the items are separate measures. |
| 4 | P04_BIST_constraints.png | BIST Table 60 | 9 | Sorted bars. The employee-concerns item (18%) is highlighted. |
| 5 | P05_UKBDS_policy_by_size.png | UKBDS Table 49 and its confidence limits | 10 | The error bars are the publisher's 95% limits, not computed by the project. Unweighted n is shown for each size band. |
| 6 | P06_ONS_headcount_by_purpose.png | ONS Figure 8 | 10 | Grouped bars, labelled as valid responses. The caption gives the "descriptive association only" caveat. |
| 7 | P07_ONS_training_by_barrier.png | ONS Figure 11 | 11 | Grouped bars, with the multiple-response caveat. |

## Visual inspection (actually performed)

- **The seven PNGs:** each was opened and inspected individually, at full resolution.
- **The final PDF:** all 15 pages were rendered with PyMuPDF to contact sheets at 96 dpi, and page 7 was also rendered at 100 dpi. Every page was inspected. No clipped labels, no overlapping text, and no blank pages were found.
- **Captions and numbering:** captions are numbered 1–7 in order. Each one is cited in the text before its figure appears.
- **Known cosmetic point:** some white space follows Figures 4 and 5 on pages 9 and 10. The cause is the keep-with-caption rule. It is acceptable and does not affect readability.

## Superseded material

- The earlier N- and R-series figures (eight images, in inconsistent styles, with "Figure N0x" text inside the image) are no longer used by the paper.
- They remain on disk as historical outputs (`outputs/charts/V*.png`, `outputs/charts/paper_restored/R*.png`) and are not deleted. This preserves the evidence trail.

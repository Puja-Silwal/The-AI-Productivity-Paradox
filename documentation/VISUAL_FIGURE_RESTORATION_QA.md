# Visual figure restoration QA

## Correction

The authoritative paper is `paper/COM7203_Assessment2_80Plus_Final.docx`. Its figure media files 3, 4, 6, 7 and 8 were blank white PNGs (6,011 bytes each) despite traceability records pointing at notebook cells. The mapped notebook image exports are also blank. They were therefore **regenerated**, not represented as original exports, from the existing validated tables using the same metric selections recorded for notebook cells 37-39 and 35-36. The reproducible renderer is `src/regenerate_missing_paper_figures.ps1`.

## Figure mapping and verification

| Figure | Source / method | Paper image | QA status |
|---|---|---|---|
| 1 | ONS; existing traceability maps N01 cell 19 | `word/media/figure1.png` | Embedded PNG present and nonblank by sampled-pixel check; original-vs-paper exactness not re-evaluated in this correction. |
| 2 | BIST; existing traceability maps N03 cell 25 | `word/media/figure2.png` | Embedded PNG present and nonblank by sampled-pixel check; original-vs-paper exactness not re-evaluated in this correction. |
| 3 | PwC PWC06/PWC08; N10 cell 37; validated PwC v2 CSV | `outputs/charts/paper_restored/R03_PwC_quality_and_employer_value.png` | Regenerated; inserted; paper media equals renderer output. Denominators not reported in accessible project source. |
| 4 | PwC PWC07/PWC09/PWC10/PWC20; N11 cell 38; validated PwC v2 CSV | `outputs/charts/paper_restored/R04_PwC_work_conditions.png` | Regenerated; inserted; paper media equals renderer output. PWC20 population differs from the other items; caveat printed on figure. |
| 5 | UKBDS; existing traceability maps N05 cell 27 | `word/media/figure5.png` | Embedded PNG present and nonblank by sampled-pixel check; original-vs-paper exactness not re-evaluated in this correction. |
| 6 | BIST skills/accuracy metrics; N12 cell 39; validated BIST CSV | `outputs/charts/paper_restored/R06_BIST_skills_and_accuracy_constraints.png` | Regenerated; inserted; paper media equals renderer output. Weighted estimates; question bases may differ and are not fully reported. |
| 7 | ONS headcount conditional shares; N08 cell 35; project ONS table | `outputs/charts/paper_restored/R07_ONS_conditional_headcount.png` | Regenerated; inserted; paper media equals renderer output. Conditional valid-response bases differ; descriptive only. |
| 8 | ONS training by expertise barrier; N09 cell 36; project ONS table | `outputs/charts/paper_restored/R08_ONS_training_by_expertise_barrier.png` | Regenerated; inserted; paper media equals renderer output. Subgroup bases differ and responses are multiple-response; not causal. |

The five regenerated exports are 2100 x 1360 PNGs with source and methodological notes visible. Automated structural verification found all eight paper media assets present and nonblank using sampled pixels and matched all eight embedded image SHA-256 hashes to their mapped export. Appendix A was restored in the DOCX from the existing project traceability text because the DOCX heading had no content. This is not a page-by-page PDF inspection. The final PDF export and the requested Python test/notebook/dashboard runs were not completed in this pass; no successful result is claimed for them. Word counts are reported separately in `documentation/FINAL_COMPLETION_STATUS.md` using an explicit XML text-token method.

## Reproducibility

Run from the project root: `powershell -NoProfile -ExecutionPolicy Bypass -File src/regenerate_missing_paper_figures.ps1`. Inputs are the existing validated PwC and BIST CSVs and ONS derived tables. The script does not modify those inputs.

## Update — 10 December 2026: Word compatibility and figure geometry

A later technical review opened the DOCX in Microsoft Word, which the checks above did not do.
Every committed version failed to open. Two defects were found and fixed with
`python -m src.paper_figures --repair`. The paper's text was verified identical before and after
(5,727 words).

1. **Invalid XML namespace.** `word/document.xml` declared `xmlns:ns5="\n xmlns xml w"`, and two
   Appendix A paragraphs were written as `<ns5:p>`. Word rejected the document. The paragraphs
   are now standard `<w:p>` elements and the invalid declaration has been removed.
2. **Distorted figures.** Figures 3, 4, 6, 7 and 8 were displayed at a 1.333 aspect ratio, but
   their images are 1.544 (2100 × 1360 px), so they appeared about 16% taller than drawn. Display
   heights were corrected and the 6-inch width kept.

Figure 1 was also replaced with the corrected notebook export N01. The old export showed literal
`<br>` HTML from the ONS download in its axis labels and had no zero baseline. Pixel size and
values are unchanged.

After these fixes, Word opens the paper (30 pages, 8 figures). `tests/test_paper.py` now checks
that all eight embedded images hash-match their generators and that the DOCX has no namespace
or aspect-ratio defects.

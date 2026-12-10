# Academic and statistical audit

**Version audited:** `paper/COM7203_Assessment2_Final_Submission` (`.md`, `.docx` and the 15-page `.pdf`).

**Date:** 10 December 2026.

**What I read:** the full PDF, plus the raw ODS/XLSX files behind every figure that is quoted.

## 1. How numbers reach the paper

Every quantitative statement is traceable to one of the following:

| Source | Extracted by | Processed output |
|---|---|---|
| BIST 2026 Tables 60, 65, 67, 68 and 78 | `src/paper_evidence.py`, reading every response option, its weighted share, and its unweighted and weighted bases | `data/processed/BIST_2026_Detail.csv` (53 rows) |
| UKBDS 2026 Table 49, estimates and the published 95% lower and upper confidence limits | `src/paper_evidence.py` | `data/processed/UKBDS_2026_Policy_CI.csv` (22 rows) |
| ONS adoption trend | `src/paper_evidence.py`, which computes descriptive trend summaries | `outputs/tables/ons_trend_robustness.csv` |
| ONS sector rates | `src/paper_evidence.py` | `outputs/tables/ons_sector_dispersion.csv` |
| ONS Figures 8 and 11, and the PwC items | Validated in the earlier pipeline (unchanged) | `data/processed/*Validated*.csv` |

`tests/test_paper_evidence.py` re-extracts every value from the raw files and asserts both of the following:

- the processed detail tables are identical to a fresh extraction;
- the headline values already validated in the earlier pipeline (71, 60, 67, 50) agree with the new detail extraction.

## 2. Spot-check of every number in the paper

| Claim in paper | Raw value | Base | Result |
|---|---|---|---|
| Adoption 11.9% → 34.9% | ONS Figure 1, Sep 2023 and Jun 2026 waves | 10+ employees | ✔ |
| YoY change 5.9–6.8 pp, then 9.4–11.5 pp | 5.9, 6.4, 6.8; then 10.3, 9.4, 10.5, 11.5, 9.8 | Same-quarter pairs | ✔ |
| Linear slope 5.8 vs 10.8 pp/yr | 5.77 (first 6 waves), 10.78 (last 6) | 12 waves | ✔ (rounded) |
| Log-odds slope 0.46 → 0.54 | 0.459, 0.543 | 12 waves | ✔ |
| Sector median 22.0; ICT 58.3; construction 13.0 | Median 22.0; IQR 20.6–32.2 | 13 sectors | ✔ |
| 71% productivity, 60% processes, 17% retention/wellbeing | BIST Table 65 | Unweighted 1,224 / weighted 1,116 | ✔ |
| 50% increase; 21% gain ≥10%; 42% no change | BIST Table 68: 29 + 14 + 7 = 50; 14 + 7 = 21; 42 | Same base | ✔ |
| Costs 24 / 9 / 64 | BIST Table 67 | Same base | ✔ |
| Motives 71% efficiency, 27% employee experience | BIST Table 78 | Users and planners, base 1,460 | ✔ (base stated as "using or planning to use") |
| Barriers 67 / 64 / 56; 18% employee concerns | BIST Table 60 | 1,224 | ✔ |
| PwC 70 / 63 / 58 / 45 / 44 | PwC release | 2,023 surveyed; item bases unpublished | ✔ (caveat stated) |
| Formal policy 5.2 (3.4–7.1); informal 12.1; none 81.9 | UKBDS Table 49 and its confidence limits | 1,870 | ✔ |
| Micro 7.8 (6.0–9.7); large 56.0 (45.8–66.1) | UKBDS Table 49 | n = 960; n = 100 | ✔ The intervals do not overlap. |
| Headcount: 63.1 / 6.2 / 1.1 versus 51.6 / 2.7 / 1.8 | ONS Figure 8 | Valid responses | ✔ |
| Training: 62.0 vs 26.4; automate 12.2 vs 17.0 | ONS Figure 11 | 10+ employees | ✔ |
| "Four times as often" (71 vs 17) | 71 / 17 = 4.2 | Same base | ✔ |

**No discrepancies were found in the paper.**

## 3. Statistical rigour: what was added and what was deliberately not

**Added, because the data supports it:**

1. **Same-base comparison (BIST Tables 65 and 68).**
   - Productivity (71%) and staff retention or wellbeing (17%) were answered by the same 1,224 respondents to the same question.
   - Comparing them is therefore legitimate. This is the strongest evidence in the paper.
   - The paper also states that they are multiple-response shares, not parts of one total.
2. **Magnitude decomposition (Table 68).** The 50% "increase" was split into bands, which shows that only 21% report gains of 10% or more. This is a sensitivity check on the 71% headline.
3. **Published confidence intervals (UKBDS).**
   - Error bars in Figure 5 come directly from the publisher's lower and upper confidence-limit sheets.
   - Only one inference is drawn: micro versus large firms, where the intervals do not overlap.
4. **Trend robustness (ONS).** Four checks were made:
   - linear and log-odds slopes for the full period;
   - the same slopes for each half;
   - same-quarter year-on-year changes;
   - sector dispersion.

   On the linear scale, adoption looks as if it is accelerating, but the log-odds rate barely changes. The paper reports this as consistent with early logistic diffusion, not as a structural break. This is an honest alternative reading, not an overclaim.

**Deliberately not done, as integrity safeguards:**

- **No significance tests or confidence intervals for ONS or BIST.** Neither publication releases sampling errors for these tables. Computing intervals from assumed simple random sampling would ignore weighting and design effects, which would be manufactured precision. Section 3.4 of the paper says so.
- **No cross-survey arithmetic.** Nothing is subtracted, combined or merged across BIST, PwC, ONS and UKBDS. The paper explicitly refuses to compute "70% − 44%" for PwC.
- **No composite dividend score.** The Productivity Dividend Framework is an evidence map (Table 1). Section 4.6 explains why a score would be false precision.
- **No causal language.** Headcount differences (ONS Figure 8) are described as a "descriptive association only", with the confounders named: size, sector, and a question that asks about any headcount change rather than change caused by AI.

## 4. Academic argument

| Aspect | Assessment |
|---|---|
| Research question | Clear and evaluative. It is stated in the Abstract, §1 and §5.1. |
| Literature | 22 references: 10 peer-reviewed journal articles, 1 book chapter, 2 working papers (HBS, NBER), 1 OECD report, CRISP-DM, the PwC survey, 4 official data sources and 2 AI-tool references. The literature is organised into themes, not listed: productivity paradox and J-curve; task-based automation and the labour share; intensification and algorithmic control; and the closest causal evidence (Humlum & Vestergaard, 2025). Section 2.3 derives four distribution pathways from the literature, and those pathways frame the findings. |
| Framework | Table 1 sets out three dimensions plus a conditions domain, with the indicators each one needs and the current UK evidence for it. It is conceptual only, and the paper says so. |
| Methodology | CRISP-DM is cited. Three alternative designs are rejected with reasons, and tools are evaluated. Ethics covers the Open Government Licence, UK GDPR, self-report bias and the surveillance risk of linking data. |
| Findings | Each subsection reports the evidence and interprets it against the literature. It names alternative explanations, for example question framing for 71% versus 50%, and selection among PwC users. It also states the limits. |
| Falsifiability | Section 4.6 states the evidence that would weaken the argument. |
| Conclusions | They are qualified and follow from the findings. The recommendations are specific to each audience. |

## 5. Residual weaknesses (cannot be fixed with the available data)

- The analysis is descriptive. No model of AI effects is estimated, because the public data cannot support one. This is the main ceiling on the "Exceptional" band.
- The BIST wellbeing measure is the employer's perception of staff outcomes, not a measure taken from employees.
- PwC item denominators are unpublished, so the PwC evidence has the weakest provenance.
- **Metadata correction made in this audit:** `data/processed/BIST_2026_Validated.csv` recorded the BIST publication date as 2026-06-18.
  - The GOV.UK Content API gives a first-publication date of **2026-10-29**.
  - The field was corrected, and the dependent output tables were regenerated. Only the date column changed.
  - The paper's reference already used the correct date.

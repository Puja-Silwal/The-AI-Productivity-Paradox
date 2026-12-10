# Word count report

**Version counted:**
- `paper/COM7203_Assessment2_Final_Submission.md`, which is the authoritative source;
- `.docx`, which is built from that Markdown by `python -m src.build_paper`;
- `.pdf`, which Word exported from the DOCX.

**Date:** 10 December 2026.

**How to reproduce:** `python -m src.word_count`. The count is made by section and by kind: running text, headings, captions and table cells.

## Brief rule

The brief asks for "approximately 4,000 words, excluding abstract, references and appendices".

The Use of Generative AI statement is a template-mandated declaration, not argument. It is reported separately below. It is excluded from the body count, in the same way as the abstract.

## Counts

| Component | Words | Counted in the brief's limit? |
|---|---:|---|
| Title block | 26 | No (front matter) |
| Abstract | 337 | No (explicitly excluded) |
| Use of Generative AI statement | 213 | No (declaration) |
| **Body running text (§1–§5)** | **3,608** | **Yes** |
| Body headings | 115 | Arguably |
| Figure and table captions | 266 | Arguably |
| Table cells (Tables 1–2) | 169 | Arguably |
| **Body, all components** | **4,158** | Upper bound |
| References | 510 | No |
| Appendix A (traceability; text and table, excluding heading) | 156 | No |
| Appendix B (AI use record) | 120 | No |

Body running text by section:

| Section | Words |
|---|---:|
| 1. Introduction | 318 |
| 2. Background Reading and Research | 730 |
| 3. Methodology | 764 |
| 4. Discussion and Findings | 1,409 |
| 5. Conclusions and Recommendations | 387 |

Word's own statistic for the whole DOCX is 5,678 words. That figure includes the abstract, the declaration, the references and the appendices, so it is not the measure the brief uses.

## Judgement

- **Strict reading** (running text only): 3,608 words. That is 9.8% under 4,000, which is within "approximately".
- **Conservative reading** (all body components): 4,158 words. That is 4.0% over, also within "approximately".
- **Either way the paper complies.** The previous version had 4,263 words of running text, which is 6.6% over. The rewrite cut repetition, and the space saved went to the new same-base analysis and the literature.
- **Balance across sections:** Findings take 39% of the running text, Methodology 21%, Background 20%, Introduction 9% and Conclusions 11%. Weighting the analysis most heavily suits a data-science paper.

The abstract has 337 words, against the template's "about 500 words, not counted". It is shorter than the template suggests but covers aim, method, findings and contribution. The brief does not penalise this.

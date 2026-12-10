# Compliance matrix

**Version:** `paper/COM7203_Assessment2_Final_Submission.docx` / `.pdf` (15 pages), 10 December 2026.

**Requirements:** quoted from `assessment/official_assessment_brief.pdf` and `assessment/journal_paper_template.docx`.

**Rubric weights:** the brief has none. It marks by threshold bands: Pass 50, Merit 60, Distinction 70, Exceptional 80+. Each band requires all of the bands below it, and the mark may be capped if an essential pass requirement is missed. The "Marking impact" column therefore names the band a requirement affects, not a percentage weight.

**Page numbers:** refer to the final PDF.

## A. Submission requirements

| Requirement | What the paper delivers | Evidence location | Quality | Weakness | Correction made | Marking impact |
|---|---|---|---|---|---|---|
| Completed paper using the COM7203 Journal Paper Template | Title, name, ID, "Computer Science, Leeds Trinity University". Then the Abstract, Use of Generative AI, Index Terms, §1–§5 with the template's headings and sub-headings, References and Appendices. | p. 1–15 | Strong | The DOCX is built programmatically, with styles taken from the earlier template-based version, rather than typed into the template file | Order and heading names were checked against the template. The Methodology sub-headings now match exactly (3.1–3.5). Index Terms are alphabetical and comma-separated. | Pass gate. Met. |
| Evidence of generative-AI use | A truthful declaration that Codex drafted the paper text and Claude Code edited it. Appendix B gives a dated table of sessions with their log identifiers. The full unaltered transcripts were exported from the tools' own logs. | p. 1–2; p. 15; `ai_use/` (local, private) | Good | The transcripts are **not inside the paper**. They must be attached to the Moodle submission by the student. They are kept out of GitHub for privacy. | Transcripts exported from the original session logs. Nothing was fabricated, and no screenshots were invented. | **Critical.** Non-disclosure risks a mark of 0. Disclosure is now made; attaching the evidence is up to the student. |
| AI tools referenced in APA | OpenAI (2026) and Anthropic (2026), in software format | References | Good | The student must confirm that no other tool was used | Added the model names and dates of use | Integrity |
| "Must represent your own thinking" | The declaration records which ideas came from Assessment 1: the question, the framework, and "who benefits?" | AI declaration | Acceptable, with risk | **The paper text was AI-drafted and AI-edited.** Under the brief this is the largest risk to the mark, and it is the student's to manage. | Honest attribution. Nothing was hidden or disguised. | Could lower the mark or prompt a demonstration |
| Supporting appendices referred to | Appendix A (traceability) and Appendix B (AI record) | p. 14–15 | Strong | — | Both rebuilt for the final figures | Pass |
| Approximately 4,000 words, excluding abstract, references and appendices | 3,608 words of running text; 4,158 with headings, captions and tables | `01_WORD_COUNT_REPORT.md` | Strong | — | Cut from 4,263 words (6.6% over) | Pass. Met. |

## B. Approach and marking criteria

| Requirement | What the paper delivers | Evidence location | Quality | Weakness | Correction made | Marking impact |
|---|---|---|---|---|---|---|
| Relevant problem, building on Assessment 1 | The distribution of AI productivity gains, a question carried over from the Assessment 1 presentation | §1, p. 2 | Strong | — | The audiences (employers, employees and policymakers) are now stated explicitly | Pass and Merit |
| Literature and industry practice, critically synthesised | Four themed strands lead to four distribution pathways, which then frame §4. Six new peer-reviewed or NBER sources were added. | §2, p. 3–4 | Strong | No UK-specific causal study exists to engage with | Added the J-curve, task displacement, the labour share, intensification, algorithmic control, and Danish linked data | Distinction. Moves towards Exceptional. |
| Datasets selected and justified | Table 2 gives each source's population, base, measures and role. The weakness of each source is stated. | §3.2, p. 5 | Strong | PwC relies on a release, not microdata | The BIST 32% adoption figure was marked provisional and not used | Merit and Distinction |
| Methodology (CRISP-DM) | Adapted CRISP-DM, cited, plus three alternative designs rejected on validity grounds | §3.1, p. 4–5 | Strong | — | Added the Chapman et al. (2000) citation | Distinction |
| Data preparation | SHA-256 checksums, extraction from the raw files, missing values left as missing, the PwC CSV rebuilt | §3.3; tests | Strong | — | New raw-to-processed extraction with tests | Merit |
| Analytical techniques and tools, critically evaluated (Learning Outcome 2) | Same-base comparisons, published confidence intervals, trend robustness checks. Python, Dash and Power BI are evaluated. | §3.4, p. 5–6 | Good | The analysis is descriptive. No model can be justified on aggregate data. | New robustness analysis; tool evaluation added | **Distinction.** This is the main limit on reaching Exceptional. |
| Effective visualisations | Seven figures in one consistent style, each with its source, base and caveat in the caption | §4, p. 7–11 | Strong | Some white space after Figures 4 and 5 | All seven regenerated; "Figure Nxx" titles removed from the images; confidence-interval error bars added | Distinction |
| Interpretation and significance | Each finding is linked to the literature, with alternative explanations considered | §4.1–4.5 | Strong | — | Rewritten throughout | Distinction |
| Critical evaluation of methods, decisions and outcomes | §4.6 covers limits and states what would falsify the argument. The framework itself is evaluated. | §4.6, p. 11 | Strong | — | Added | Distinction and Exceptional |
| Ethical, legal and practical implications | OGL, UK GDPR, self-report bias, misrepresentation, and the surveillance risk of linked measurement | §3.5, p. 6 | Strong | — | The legal basis was made explicit | Distinction |
| Evidence-based conclusions and recommendations | Qualified conclusion; recommendations for each audience; future research design | §5, p. 11–12 | Strong | The recommendations are practical rather than novel | Tied to specific findings (for example the 5% formal-policy rate) | Distinction |
| Professional paper | Consistent styles, a page-number footer, numbered tables and figures, APA 7 | Whole paper | Strong | — | Built reproducibly from Markdown | Distinction |
| Learning Outcomes 1 and 4: analytics understanding and interpretation of results | Inferential limits are handled explicitly (no tests without sampling errors; no cross-survey arithmetic) | §3.4, §4 | Strong | — | — | Distinction |
| Learning Outcome 3: inform decisions and create value | Recommendations and the policy measurement agenda | §5.2 | Good | — | — | Merit and Distinction |

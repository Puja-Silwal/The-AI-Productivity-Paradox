# Submission readiness report

**Date:** 10 December 2026.

**Files to submit:** `paper/COM7203_Assessment2_Final_Submission.docx` and its PDF (15 pages).

**Built by:** `python -m src.build_paper`, from `paper/COM7203_Assessment2_Final_Submission.md`.

**PDF:** exported by Microsoft Word from that DOCX.

## Verdict

The document itself is **ready for submission**. Its content, structure, figures, references and word count meet the brief, and every check below was actually run.

The submission as a whole is ready **once the student has completed the items in section C**. Only the student can complete them.

## A. Checks performed

| Check | Result |
|---|---|
| Full test suite (`pytest -m "slow or not slow"`) | **87 passed, 0 failed.** This includes notebook execution, the dashboard, source reconciliation and byte-identical regeneration of outputs. |
| Ruff on the paper modules, pipeline, dashboard and tests | All checks passed |
| Embedded figures against the generators (`src.paper_figures`) | 7/7 byte-identical; DOCX integrity clean |
| DOCX against the build from the Markdown | Identical member by member (`tests/test_build_paper.py`) |
| Word opens the DOCX | Yes: 15 pages, 7 figures, 4 tables |
| PDF visual inspection | All 15 pages rendered and inspected. No blank pages, clipping or Markdown artefacts. Every DOCX paragraph is present in the PDF. |
| Word count | 3,608 words of running text, or 4,158 with headings, captions and tables, against a limit of about 4,000 |
| Numbers in the paper | Every value checked against the raw source tables (`02_ACADEMIC_AND_STATISTICAL_AUDIT.md`) |
| References | 22. DOIs checked against Crossref; government sources against the GOV.UK Content API. The PwC date could not be re-checked live (HTTP 403). |
| AI declaration | Truthful: it states that Codex drafted the text and Claude Code restructured and edited it. Appendix B lists the dated sessions from the tools' logs. |

## B. Layout of the final PDF

| Pages | Content |
|---|---|
| 1–2 | Title block, Abstract, Use of Generative AI, Index Terms |
| 2–4 | 1 Introduction; 2 Background (Table 1, the Productivity Dividend Framework) |
| 4–6 | 3 Methodology (Table 2, the evidence base) |
| 6–11 | 4 Discussion and Findings (Figures 1–7) |
| 11–12 | 5 Conclusions and Recommendations |
| 12–14 | References (22) |
| 14 | Appendix A, traceability |
| 15 | Appendix B, AI use record |

## C. What only the student can do

1. **Attach the AI-use evidence to the Moodle submission.**
   - The brief requires "dated screen shots … or copy and paste your AI chat" in the appendices.
   - The full transcripts were exported, unaltered, from the tools' own session logs. They are in `ai_use/`:
     - `CODEX_SESSION_TRANSCRIPTS_2026-12-08_to_10.md` (612 messages);
     - `CLAUDE_CODE_SESSION_TRANSCRIPT_2026-12-10.md`.
   - They are deliberately **not** on GitHub, because they contain local paths and private working notes.
   - Attach them as a supporting appendix file, or as the module leader directs. Appendix B tells the reader they accompany the paper.
2. **Confirm that the declaration is complete.**
   - No evidence of other AI tools was found on this machine. That includes ChatGPT in a browser and Copilot.
   - If any other tool was used, add it to the declaration and the references.
3. **Prepare to defend the work.**
   - The brief says "We may ask for a demonstration", and it requires that the work "represent your own thinking".
   - The paper text was AI-drafted, so the student should be able to explain, unaided, each of the following:
     - the research question;
     - the framework (from Assessment 1);
     - why same-base comparisons are valid and cross-survey ones are not;
     - why there are no significance tests for ONS and BIST;
     - what each figure shows.
4. **Check the Moodle file-naming and format rules**, and submit the DOCX, the PDF or both, as the module requires.
5. **Make the submission yourself.** Nothing has been submitted to Moodle by this process.

## D. Known residual limitations (disclosed in the paper)

- The evidence is self-reported, and the populations differ across sources.
- There are no sampling errors for ONS or BIST, so no significance tests were run.
- PwC item bases are unpublished.
- No UK source measures value sharing. This is the paper's central finding, not a defect.

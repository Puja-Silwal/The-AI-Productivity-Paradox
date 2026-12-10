# APA 7 reference audit

**Version:** final paper, 10 December 2026. There are 22 references, all of them cited in the text, and every in-text citation has an entry in the reference list.

## How the references were verified

- **Journal articles and DOI-bearing works:** metadata were retrieved live from the **Crossref API** on 10 December 2026, and authors, year, title, volume, issue, pages and DOI were compared.
- **UK government publications:** the date, title and publishing department were checked with the **GOV.UK Content API**.
- **ONS and Bank of England:** release dates were taken from the publishers' own pages.
- **PwC, OECD, HBS and NBER:** these web pages refused automated access (HTTP 403 or an outage) during the audit. Where a DOI exists (OECD, NBER), Crossref was used. The PwC date (17 June 2026) comes from the project's acquisition record. It could not be re-checked live, and is flagged below.

## Reference-by-reference

| Reference | Type | Verified via | Status |
|---|---|---|---|
| Acemoglu & Restrepo (2018), *AER* 108(6) 1488–1542 | Journal | Crossref | ✔ |
| Acemoglu & Restrepo (2019a), in Agrawal et al. (Eds.), pp. 197–236 | Book chapter | Crossref | ✔ |
| Acemoglu & Restrepo (2019b), *JEP* 33(2) 3–30 | Journal (**new**) | Crossref | ✔ |
| Anthropic (2026), *Claude Code* | Software / AI tool | Vendor page | ✔ APA software format |
| Autor et al. (2020), *QJE* 135(2) 645–709 | Journal (**new**) | Crossref | ✔ |
| Bank of England (2026, February 5), DMP | Statistical release | Publisher page | ✔ |
| Brynjolfsson (1993), *CACM* 36(12) 66–77 | Journal | Crossref | ✔ |
| Brynjolfsson, Li & Raymond (2025), *QJE* 140(2) 889–942 | Journal | Crossref | ✔ |
| Brynjolfsson, Rock & Syverson (2021), *AEJ: Macro* 13(1) 333–372 | Journal (**new**) | Crossref | ✔ |
| Chapman et al. (2000), *CRISP-DM 1.0* | Technical guide | Standard citation; no DOI | ✔ Cited by the template |
| Dell'Acqua et al. (2023), HBS WP 24-013 | Working paper | Earlier project verification; HBS page 403 | ✔ (no DOI) |
| Department for Business, Innovation, Science and Trade (2026, October 29), *AI adoption survey 2026* | Government report | GOV.UK Content API | ✔ **The date was corrected from June to October** in the processed metadata |
| DCMS & DSIT (2026, June 18), *UK business data survey 2026* | Official statistics | GOV.UK Content API | ✔ |
| Green (2004), *Industrial Relations* 43(4) 709–741 | Journal (**new**) | Crossref | ✔ |
| Humlum & Vestergaard (2025), NBER WP 33777 | Working paper (**new**) | Crossref (doi 10.3386/w33777) | ✔ |
| Kellogg, Valentine & Christin (2020), *AMA* 14(1) 366–410 | Journal (**new**) | Crossref | ✔ |
| Khalil et al. (2025), *J. Business Research* 199, 115456 | Journal | Crossref | ✔ |
| Noy & Zhang (2023), *Science* 381(6654) 187–192 | Journal | Crossref | ✔ |
| OECD (2024), *Using AI in the workplace* | Report | Crossref (doi 10.1787/73d417f9-en) | ✔ |
| ONS (2026, July 20), *Artificial intelligence in UK businesses: 2023 to 2026* | Statistical article | Publisher page | ✔ |
| OpenAI (2026), *Codex* | Software / AI tool | Vendor page | ✔ APA software format |
| PwC UK (2026, June 17), *UK hopes and fears survey 2026* | Professional survey | Project record; page 403 | ⚠ The date could not be re-checked live |

## Format checks

- **Ordering:**
  - entries are alphabetical by first author;
  - same-author, same-year works take a/b suffixes (Acemoglu & Restrepo 2019a and 2019b), which matches the in-text use.
- **Authors and titles:**
  - "&" is used before the final author;
  - up to 20 authors are listed in full (Dell'Acqua et al. has 9);
  - article titles are in sentence case, while journal titles and volume numbers are in italics.
- **DOIs:** DOIs are written as `https://doi.org/...` URLs, and there are no "Retrieved from" phrases.
- **Publication details:** group authors are written in full (no abbreviations in the list), and report numbers appear in parentheses after the title.
- **Layout:** the DOCX uses a hanging indent for reference entries.
- **In-text citations:**
  - "et al." is used for 3+ authors from the first citation;
  - "&" is used inside parentheses and "and" in narrative citations;
  - the in-text group-author abbreviation "DCMS & DSIT" is used consistently.

## Residual points

- **AI-tool references:** APA 7 treats generative-AI tools as software. Two points depend on the student:
  - the exact model and version names should be confirmed;
  - any other tool used (for example ChatGPT in a browser) must also be declared and referenced. No evidence of such use was found on this machine.
- **PwC date:** this relies on the project's acquisition record, because live verification was blocked.

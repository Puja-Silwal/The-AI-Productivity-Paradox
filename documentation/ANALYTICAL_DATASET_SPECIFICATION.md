# Analytical dataset specification

## Required schema

Every source-specific table should contain: `metric_id`, `source_id`,
`source_file`, publication/release date, fieldwork period, original question or
measure, value, unit, population, denominator, weighting, multiple-response flag,
status, caveat and transformation.

## Tables created

- `BIST_2026_Validated.csv`: official employer adoption, productivity, process,
  cost, skills and accuracy measures.
- `BIST_2025_2026_Comparison.csv`: adoption comparison, explicitly marked
  indicative rather than harmonised causal trend.
- `ONS_2023_2026_Validated.csv`: official wave, sector, purpose, headcount and
  training measures with conditional denominators preserved.
- `PwC_UK_2026_Validated.csv`: official employee headline measures; item bases are
  provisional where the accessible release does not state them.
- `UKBDS_2026_Validated.csv`: Table 49 policy measures, including the exact
  population-specific interpretation of 17%.
- `BoE_January_2026_Context.csv`: weighted macroeconomic context only.

No table is a respondent-level merge. A later Power BI model must use source,
population and denominator as visible dimensions and prevent misleading subtraction
of percentages from different surveys.

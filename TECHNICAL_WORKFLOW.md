# Technical Workflow

## Current stage

Complete. The workflow below has been implemented; see `README.md` for the commands that
reproduce every output and `documentation/TECHNICAL_QA_REPORT.md` for the latest verification.

## Workflow

1. Preserve original files.
2. Acquire official source tables in a later approved stage.
3. Inspect source populations, question wording, weights, denominators and missingness.
4. Create source-specific interim tables.
5. Validate every metric against its original publication.
6. Produce reproducible descriptive analysis.
7. Generate objective-linked charts.
8. Compare Python outputs with any Power BI outputs only after validation.
9. Write interpretation and recommendations from the verified evidence.

## Method boundary

The current data supports frequency analysis, percentage summaries, cautious trend analysis and source-aware comparison. It does not support causal inference, matched employer–employee analysis, individual-level modelling or a net productivity-dividend calculation.

## Reproducibility requirements

Every processed metric must retain:

- source identifier;
- original URL;
- publication and fieldwork dates;
- population and denominator;
- question or measure wording;
- transformation history;
- validation status;
- caveat.

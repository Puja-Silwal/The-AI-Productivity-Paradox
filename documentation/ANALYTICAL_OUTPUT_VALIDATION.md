# Analytical output validation — Stage 5

## Dataset validation

| Dataset | Rows | Columns | Null cells | Result |
|---|---:|---:|---:|---|
| BIST 2026 | 9 | 15 | 0 | PASS |
| BIST 2025/2026 | 4 | 10 | 0 | PASS |
| ONS 2023–2026 | 10 | 13 | 0 | PASS |
| PwC 2026 v2 | 20 | 15 | 0 | PASS |
| UKBDS 2026 | 4 | 14 | 0 | PASS |
| BoE context | 2 | 13 | 0 | PASS |

The validation summary is reproduced in [validation_summary.csv](../outputs/tables/validation_summary.csv).

## Reconciliation checks

- PwC v2 contains 20 documented metric IDs and preserves all Stage 3 values.
- PwC v2 has a consistent 15-field schema under strict CSV parsing.
- Every generated analytical table is derived from one source-specific dataset.
- All percentage chart inputs are numeric and bounded within 0–100.
- No suppressed value was converted to zero.
- Bank of England data is isolated in a discussion-only context table and is not
  used in dashboard outputs.

## Output review status

The generated charts are structurally valid PNG outputs and use titles, units,
source attribution and methodological caveats. PwC charts are explicitly marked
provisional because item-specific technical denominators remain unavailable.
Power BI development remains out of scope until user approval.

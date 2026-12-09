# Python analysis plan

Python is intended for inspection, validation, descriptive analysis and chart
generation. The available interpreter is Python 3.13.17. Environment configuration
through the VS Code helper failed. The current environment contains `pytest`,
`requests`, `openpyxl` is absent from the package list, and neither `pandas` nor
`matplotlib` is installed. No packages are to be installed without approval.

## Required operations

| Operation | Input | Variables/population | Output | Limitation |
|---|---|---|---|---|
| Schema and provenance validation | All processed CSVs | Required fields, source IDs, status, units | Validation report | Cannot repair silently |
| ONS adoption trend | ONS Figure 1 | Wave period, adoption percentage; 10+ employees | Line chart and table | Wave estimates, not a panel |
| ONS technology intensity | ONS Figure 2 | Mean technologies among adopters | Point/line chart | Mean is not productivity |
| ONS sector/size comparison | ONS Figures 3 and 5 | Sector, size, AI use/purpose | Grouped bars | Different constructs and denominators |
| BIST employer value | BIST validated table | Productivity, process, costs among AI users | Annotated bars | Self-reported and question-specific bases |
| ONS headcount context | ONS Figure 8 | No change/reduced/increased among operational users | Conditional stacked bars | Not causal and excludes not sure/N/A |
| PwC employee experience | PwC validated table after repair | Quality, skills, workload, complexity, energy, fear, empowerment | Grouped diverging bars | Item denominators unavailable; provisional |
| Skills and training | BIST and ONS Figures 11–12 | Skills barrier, training response/coverage | Condition comparison | Subgroup and multiple-response denominators |
| Governance and oversight | UKBDS Table 49 and BIST oversight | Formal/informal/no policy; human oversight | Separate governance charts | Policy presence is not implementation |
| Cross-source synthesis | Output tables only | Source, population, denominator, status | Evidence matrix | No correlation, regression or subtraction |

## Validation gates

- Parse every CSV with strict field-count checks.
- Reject malformed rows rather than shifting columns.
- Require numeric percentages to lie between 0 and 100.
- Preserve suppression markers and missing values.
- Require source, population, denominator, unit and status before plotting.
- Check duplicate metric IDs against period or subgroup fields.
- Reconcile chart values to source files and maintain a value-level audit table.

## Methods explicitly not used

No causal modelling, regression, significance testing, clustering, machine learning,
synthetic correlation, matched employer–employee analysis or national dividend score
will be used. These methods would exceed the identification capacity of aggregate,
independent survey evidence.

# Final Python Dash/Plotly Dashboard Validation

## Result

**PASS WITH LIMITATIONS.** The Python Dash application was started locally and all five pages rendered through browser navigation. The automated test suite completed with **6 passed** and one non-fatal pytest cache-permission warning.

## Pages checked

1. UK AI Adoption Landscape — adoption evidence and caveat visible.
2. Employer-Reported Productivity and Organisational Value — BIST chart, labels and self-report limitation visible.
3. Employee Experience and AI-Related Work Changes — PwC chart, denominator caveat and non-causal warning visible.
4. Organisational Conditions and Responsible AI — UKBDS chart and policy-effectiveness caveat visible.
5. Productivity Dividend Evidence Map — qualitative evidence map, separate populations and no-score caveat visible.

## Integrity checks

- Source-specific filters are used; populations are not artificially joined.
- The dashboard states that percentages are descriptive, not causal.
- Employee experience is not presented as employee value sharing.
- The evidence map does not calculate a numerical productivity-dividend score.

## Limitations

This was a functional browser and automated-test check, not exhaustive testing of every filter combination, responsive breakpoint, browser or deployed environment. Power BI Desktop is not required by the evidenced Python visualisation scope and is removed from the submission blockers.

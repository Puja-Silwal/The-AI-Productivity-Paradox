# Final Notebook Visualisation Quality Audit

## Execution and reproducibility

The authoritative notebook was executed from a clean kernel into a separate QA copy. Result: **50 total cells; 31 code cells; 31 executed; 0 error outputs**. The source notebook was not overwritten. Runtime warnings related to Windows/Jupyter transport were environmental and did not produce notebook errors.

## Cell and output inspection

The notebook includes source inventory, original-data extraction, validated source tables, cleaning/validation, descriptive analysis, visualisation, interpretation, export, original ODS spot checks and complete spreadsheet inspection. Stored outputs contain 42 display-data outputs and 9 stream outputs, including 11 PNG-bearing cells and one Plotly output.

## Visualisation quality findings

- ONS adoption trend: line chart is appropriate for repeated waves; period and reported percentage are explicit; interpretation remains non-causal.
- ONS sector adoption: stacked horizontal bars distinguish single and multiple use cases; the component-sum limitation is documented.
- ONS technology intensity: Plotly line chart is appropriate for a conditional mean over waves; the conditional-mean limitation is retained.
- BIST employer value/cost measures: bar presentation is appropriate for separate reported shares; item-specific bases are not collapsed into one index.
- PwC employee experience/work conditions: horizontal bars support long labels; item-specific denominators are explicitly unavailable and no cross-item causal comparison is claimed.
- UKBDS policy status: categorical bars are appropriate; policy presence is not interpreted as effectiveness.
- ONS training/headcount context: grouped bars show subgroup structure; multiple-response and non-causal limitations are retained.
- Evidence map: qualitative matrix is appropriate and explicitly does not calculate a productivity-dividend score.

## Accessibility and presentation

The chart catalogue records titles, chart types, units, denominators, sources and limitations. The notebook and outputs use readable figure sizes and labelled axes. A visual accessibility review cannot certify colour-contrast compliance for every rendered environment, but no missing titles, units or source notes were identified in the inspected specifications.

## Conclusion

The notebook is reproducible and methodologically suitable. No missing chart was identified that is necessary to answer the research question; adding charts merely to increase count is not justified.

# Final Python Visualisation Requirements Audit

## Scope and interpretation

The project’s intended visualisation implementation is Python-based: Jupyter, Pandas, NumPy, Matplotlib and Plotly are used. The available assessment/template records require appropriate visualisation and a professional journal paper, but no accessible record inspected here explicitly requires Power BI. Power BI is therefore treated as out of scope for submission readiness.

## Verified implementation

- Primary analytical artefact: `notebooks/COM7203_Complete_Data_Analysis.ipynb`.
- Python environment: project `.venv`; existing project records identify Python 3.13.17, Pandas 3.1.2 and openpyxl 3.1.5.
- Notebook structure: 50 cells, 31 code cells.
- Clean-kernel execution: 31/31 code cells executed, zero error outputs.
- Stored notebook outputs include Matplotlib/PNG outputs and one Plotly output.
- Static Python portfolio: 12 PNG/SVG chart pairs in `outputs/charts/python_analysis`.
- Dash/Plotly dashboard: five pages, validated separately in `FINAL_PYTHON_DASHBOARD_VALIDATION.md`.

## Requirement assessment

| Requirement | Result | Evidence |
|---|---|---|
| Python notebook as primary analysis | PASS | Notebook and clean rerun |
| Pandas/NumPy calculations | PASS | Library/version cell and source-specific tables |
| Matplotlib/static visualisation | PASS | 11 notebook PNG outputs and 12 exported chart records |
| Plotly/interactivity where useful | PASS | Interactive ONS intensity cell and Dash charts |
| Source attribution and denominator transparency | PASS WITH LIMITATIONS | Catalogue, captions and caveats; PwC item denominators unavailable |
| Eight paper figures traceable | PASS | Figure validation and new traceability CSV |
| No unnecessary duplicate charts | PASS | Existing portfolio retained; no new charts added |
| Power BI required | NOT ESTABLISHED | No explicit requirement found in available brief/template records |

## Conclusion

The Python visualisation implementation satisfies the evidenced COM7203 requirements. The main remaining student action is ordinary presentation review of the final DOCX, not Power BI validation.

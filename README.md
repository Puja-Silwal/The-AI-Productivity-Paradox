# The AI Productivity Dividend

COM7203 Data Science and Visualisation — Assessment 2 project.

## Research question

> To what extent do AI-driven productivity gains in UK organisations translate into benefits for employees as well as employers?

The project treats organisational value creation, employee experience and employee value sharing as distinct evidence dimensions. It does not claim matched employer–employee evidence, causation from descriptive surveys or a numerical productivity-dividend score.

## Python implementation

The reproducible analytical artefact is `notebooks/COM7203_Complete_Data_Analysis.ipynb`. The project uses Python, Pandas, NumPy, Matplotlib and Plotly. Validated source-specific tables and traceability records are retained under `data/processed/`, `outputs/` and `documentation/`.

Run the dashboard from the project root:

```powershell
.\.venv\Scripts\python.exe -m dashboard.app
```

Then open `http://127.0.0.1:8050`.

## Python dashboard

The Dash application has five source-specific pages covering adoption, employer-reported organisational value, employee experience, organisational conditions and the qualitative Productivity Dividend Evidence Map. Independent survey populations remain separate and percentages are descriptive rather than causal.

## Academic paper

The frozen final handover files are:

- `paper/COM7203_Assessment2_FINAL.md`
- `paper/COM7203_Assessment2_FINAL.docx`

The academic paper includes the research question, methodology, eight traceable figures, limitations, recommendations, APA 7 references and Appendix A.

## Reproducibility and limitations

Install the pinned Python dependencies from `requirements.txt`. Do not commit `.venv`, caches, local session attachments, private/student source material, credentials or unreleased third-party raw files. Check source licences and current university submission rules before publication or submission.

Key limitations include source-specific denominators, aggregate rather than respondent-level survey data, independent employer and employee populations, and the absence of a direct measure of employee value sharing.

See `documentation/FINAL_CORRECTED_SUBMISSION_READINESS.md` and the related final audit reports for current validation status.

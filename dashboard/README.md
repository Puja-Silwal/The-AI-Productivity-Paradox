# COM7203 Python Dashboard

Run from the project root:

```powershell
.\.venv\Scripts\python.exe -m dashboard.app
```

Open `http://127.0.0.1:8050` locally. The app loads only validated source-specific
tables from `data/processed/` and the approved qualitative evidence map from
`outputs/tables/`. It does not use the malformed PwC CSV, create cross-survey
relationships, or calculate a numerical productivity-dividend score.

# COM7203 executable analysis notebook

Open [COM7203_Complete_Data_Analysis.ipynb](./COM7203_Complete_Data_Analysis.ipynb) in VS Code.

## Run instructions

1. Open `COM7203_Assessment2` as the VS Code workspace.
2. Open the notebook.
3. Select the project interpreter: `.venv\Scripts\python.exe`.
4. Select the standard **Python 3** kernel backed by the project `.venv` (kernel name `python3`).
5. Run an individual cell with **Run Cell** to see its tables or chart directly underneath.
6. Use **Run All** to execute the complete workflow from source inventory through exports.

## Reproducibility

The notebook uses project-relative paths and reads the acquired source files from `data/raw/official/`. It uses only `PwC_UK_2026_Validated_v2.csv` for PwC analysis. It does not modify raw files or approved Stage 5 datasets. Notebook-specific charts are written to `outputs/charts/notebook/`; the summary table is written to `outputs/tables/notebook_summary_table.csv`.

Headless execution from the project root:

```powershell
.\.venv\Scripts\python.exe -m jupyter nbconvert --to notebook --execute --inplace notebooks/COM7203_Complete_Data_Analysis.ipynb
```

`tests/test_reproducibility.py` executes the notebook in a fresh kernel on every full test run and fails on any error or blank chart export. Wave labels and parsing helpers come from `src/common.py`, shared with the scripts and dashboard. Exports N01, N03 and N05 are paper Figures 1, 2 and 5 (`python -m src.paper_figures` verifies this).

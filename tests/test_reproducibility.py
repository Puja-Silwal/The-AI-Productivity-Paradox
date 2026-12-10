"""End-to-end reproducibility: regenerated outputs and the notebook are byte-stable and error-free."""
from __future__ import annotations

import hashlib

import nbformat
import pytest
from matplotlib.image import imread
from nbclient import NotebookClient

from src import complete_analysis, stage5_execute
from src.common import ROOT

pytestmark = pytest.mark.slow

GENERATED = [ROOT / "outputs" / "charts" / "python_analysis", ROOT / "outputs" / "tables"]


def _digest(folders):
    """Content hashes; text outputs are compared with normalised line endings (CRLF on Windows, LF elsewhere)."""
    def content(path):
        data = path.read_bytes()
        return data.replace(b"\r\n", b"\n") if path.suffix in {".csv", ".svg"} else data
    return {p.relative_to(ROOT).as_posix(): hashlib.sha256(content(p)).hexdigest()
            for folder in folders for p in sorted(folder.glob("*")) if p.is_file()}


def test_pipeline_regenerates_identical_outputs():
    before = _digest(GENERATED)
    stage5_execute.main()
    complete_analysis.main()
    after = _digest(GENERATED)
    changed = sorted(k for k in before if before[k] != after.get(k))
    assert changed == [], f"regeneration changed committed outputs: {changed}"


def test_notebook_executes_cleanly_from_fresh_kernel():
    path = ROOT / "notebooks" / "COM7203_Complete_Data_Analysis.ipynb"
    nb = nbformat.read(path, as_version=4)
    NotebookClient(nb, timeout=600, kernel_name="python3", resources={"metadata": {"path": str(path.parent)}}).execute()
    errors = [o for c in nb.cells if c.cell_type == "code" for o in c.get("outputs", []) if o.get("output_type") == "error"]
    assert errors == []
    exports = sorted((ROOT / "outputs" / "charts" / "notebook").glob("N*.png"))
    assert len(exports) == 11
    blank = [p.name for p in exports if imread(p)[..., :3].std() < 0.05]
    assert blank == [], f"blank notebook exports: {blank}"

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_required_project_files_exist() -> None:
    required = [
        "README.md",
        "README-CN.md",
        "OUTLINE.md",
        "research/papers.yml",
        "research/repositories.yml",
        "scripts/validate_research_registry.py",
    ]
    assert all((ROOT / path).is_file() for path in required)


def test_notebook_is_valid_and_self_describing() -> None:
    path = ROOT / "notebooks/part1-foundations/01-embodied-intelligence-system.ipynb"
    notebook = json.loads(path.read_text(encoding="utf-8"))
    assert notebook["nbformat"] == 4
    assert notebook["cells"][0]["cell_type"] == "markdown"
    assert "Embodied Intelligence" in "".join(notebook["cells"][0]["source"])

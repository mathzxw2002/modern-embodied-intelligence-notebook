# Repository Bootstrap Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Create a public, notebook-first GitHub course for tracking and teaching progress in embodied intelligence.

**Architecture:** Chinese notebooks are the initial source of truth, supported by machine-readable paper and repository registries. Lightweight Python validation and structure tests keep citations, notebooks, and required project files consistent; GitHub Actions runs the same checks on every change.

**Tech Stack:** Python 3.10+, Jupyter Notebook, PyTorch, PyYAML, pytest, GitHub Actions.

---

### Task 1: Establish the project contract

**Files:**
- Create: `README.md`
- Create: `README-CN.md`
- Create: `OUTLINE.md`
- Create: `LICENSE`
- Create: `CONTRIBUTING.md`

**Step 1:** Write the project positioning, audience, learning contract, scope boundaries, curriculum map, quick start, and roadmap.

**Step 2:** Verify every path shown in the README exists.

**Step 3:** Commit with `docs: define project curriculum`.

### Task 2: Add a runnable notebook seed

**Files:**
- Create: `notebooks/part1-foundations/01-embodied-intelligence-system.ipynb`
- Create: `requirements.txt`
- Create: `pyproject.toml`

**Step 1:** Add a self-contained notebook following `intuition -> model -> implementation -> experiment -> references`.

**Step 2:** Include a CPU-only toy observation/action pipeline with fixed seeds and assertions.

**Step 3:** Run `python -m json.tool notebooks/part1-foundations/01-embodied-intelligence-system.ipynb`.

**Step 4:** Commit with `feat: add first embodied intelligence notebook`.

### Task 3: Add research registries

**Files:**
- Create: `research/papers.yml`
- Create: `research/repositories.yml`
- Create: `research/timeline.md`
- Create: `research/radar/2026-Q3.md`
- Create: `scripts/validate_research_registry.py`
- Test: `tests/test_project_structure.py`

**Step 1:** Write tests that require unique arXiv IDs, required metadata, valid URLs, and existing curriculum paths.

**Step 2:** Run `python -m pytest -q` and confirm the tests fail before the registries and validator are complete.

**Step 3:** Implement the minimal YAML validation script and seed data.

**Step 4:** Run `python scripts/validate_research_registry.py` and `python -m pytest -q`; expect both to pass.

**Step 5:** Commit with `feat: add embodied research registry`.

### Task 4: Add continuous validation

**Files:**
- Create: `.github/workflows/ci.yml`
- Create: `.gitignore`

**Step 1:** Configure CI to install project dependencies, validate registries, validate notebook JSON, and run tests.

**Step 2:** Run the equivalent commands locally.

**Step 3:** Commit with `ci: validate course content`.

### Task 5: Publish the repository

**Files:**
- No new files.

**Step 1:** Initialize an independent Git repository on branch `main`.

**Step 2:** Inspect `git status --short` and stage only files under this project directory.

**Step 3:** Commit with `chore: bootstrap embodied intelligence notebook`.

**Step 4:** Create `mathzxw2002/modern-embodied-intelligence-notebook` as a public repository.

**Step 5:** Push `main` and verify the remote repository URL and default branch.

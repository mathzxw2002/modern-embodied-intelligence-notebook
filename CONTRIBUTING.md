# Contributing

Contributions should improve correctness, reproducibility, clarity, or coverage.

## Content rules

- Cite primary papers and official repositories.
- Record arXiv IDs and repository commit SHAs when available.
- Keep notebooks self-contained and declare compute requirements.
- Fix random seeds for toy experiments.
- Separate sourced claims from interpretation.

## Before opening a pull request

```bash
python scripts/validate_research_registry.py
python -m pytest -q
```

# Modern Embodied Intelligence Notebook

A notebook-first, research-linked course for understanding modern embodied intelligence from robot learning foundations to VLA models, world models, memory, planning, evaluation, and deployment.

**Status:** early bootstrap. The curriculum and APIs will evolve.

[中文说明](README-CN.md) · [Curriculum](OUTLINE.md) · [Research Radar](research/radar/2026-Q3.md)

## Learning contract

Each notebook follows the same path:

> intuition → minimal model → implementation → observable experiment → failure analysis → primary sources

The project favors small, inspectable experiments over opaque wrappers. CPU-friendly examples form the baseline; GPU and simulator requirements must be declared explicitly.

## What this project will cover

- Robot learning, imitation learning, reinforcement learning, and control interfaces
- Vision-language-action models and action representations
- Diffusion and flow-matching policies
- World models, memory, planning, and agentic robotics
- Data collection, evaluation, real-time inference, safety, and deployment
- A maintained paper, code, and progress radar for the field

## Repository structure

```text
notebooks/       Chinese-first, self-contained learning notebooks
embodied_ai/     Reusable minimal implementations
experiments/     Larger reproductions and simulator-based work
research/        Paper registry, repository registry, timeline, and radar
scripts/         Content and metadata validation
tests/           Lightweight project quality checks
```

## Quick start

```bash
python -m venv .venv
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
jupyter notebook notebooks/part1-foundations/01-embodied-intelligence-system.ipynb
```

Validate the repository:

```bash
python scripts/validate_research_registry.py
python -m pytest -q
```

## Scope boundaries

This is an educational and research-tracking project. It is not a production robotics stack, a benchmark leaderboard, or a substitute for primary papers and official implementations.

## Roadmap

- `v0.1`: six foundation notebooks and a maintained research registry
- `v0.2`: policy learning, VLA, and world-model modules
- `v0.3`: simulator-backed experiments and evaluation harnesses
- Later: English notebook mirror and a static course reader

## License

Course text and educational notebooks are released under [CC BY-NC-SA 4.0](LICENSE). Third-party code, papers, datasets, models, and assets retain their original licenses.

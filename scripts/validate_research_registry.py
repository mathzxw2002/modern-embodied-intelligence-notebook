from __future__ import annotations

import re
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
ARXIV_ID = re.compile(r"^\d{4}\.\d{4,5}$")


def load_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def validate_papers() -> list[str]:
    errors: list[str] = []
    papers = load_yaml(ROOT / "research" / "papers.yml").get("papers", [])
    seen: set[str] = set()
    required = {"arxiv_id", "title", "topics", "status", "url", "last_checked"}
    for index, paper in enumerate(papers, start=1):
        missing = required - set(paper)
        if missing:
            errors.append(f"paper {index}: missing {sorted(missing)}")
        arxiv_id = str(paper.get("arxiv_id", ""))
        if not ARXIV_ID.fullmatch(arxiv_id):
            errors.append(f"paper {index}: invalid arXiv ID {arxiv_id!r}")
        if arxiv_id in seen:
            errors.append(f"paper {index}: duplicate arXiv ID {arxiv_id}")
        seen.add(arxiv_id)
        expected_url = f"https://arxiv.org/abs/{arxiv_id}"
        if paper.get("url") != expected_url:
            errors.append(f"paper {index}: expected URL {expected_url}")
    return errors


def validate_repositories() -> list[str]:
    errors: list[str] = []
    repositories = load_yaml(ROOT / "research" / "repositories.yml").get("repositories", [])
    for index, repository in enumerate(repositories, start=1):
        if not str(repository.get("url", "")).startswith("https://github.com/"):
            errors.append(f"repository {index}: URL must be a GitHub HTTPS URL")
    return errors


def main() -> int:
    errors = validate_papers() + validate_repositories()
    if errors:
        print("Registry validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Registry validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

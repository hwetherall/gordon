from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]

CSV_HEADERS = {
    "data/curriculum/dishes.csv": ["id", "name", "level", "course", "notes"],
    "data/curriculum/techniques.csv": ["id", "name", "category", "description"],
    "data/curriculum/canonical_sources.csv": [
        "dish_id",
        "canonical_source_name",
        "canonical_source_url",
        "alt_source_url",
        "video_url",
        "notes",
    ],
    "data/curriculum/prerequisites.csv": [
        "prereq_dish_id",
        "dependent_dish_id",
        "rationale",
    ],
}

EXAMPLES = {
    "examples/phase0/dish-technique-tags.example.json": "phase0.dish_technique_tags.v1",
    "examples/phase0/model-disagreement-report.example.json": "phase0.model_disagreement_report.v1",
    "examples/phase0/review-queue.example.json": "phase0.review_queue.v1",
    "examples/phase0/prerequisite-graph.example.json": "phase0.prerequisite_graph.v1",
}


def fail(message: str) -> None:
    raise SystemExit(f"ERROR: {message}")


def read_csv_header(path: Path) -> list[str]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        try:
            return next(reader)
        except StopIteration:
            fail(f"{path} is empty")


def require_keys(obj: dict[str, Any], keys: list[str], path: Path) -> None:
    missing = [key for key in keys if key not in obj]
    if missing:
        fail(f"{path} is missing keys: {', '.join(missing)}")


def validate_csv_headers() -> None:
    for relative_path, expected_header in CSV_HEADERS.items():
        path = ROOT / relative_path
        if not path.exists():
            fail(f"Missing CSV template: {relative_path}")
        actual_header = read_csv_header(path)
        if actual_header != expected_header:
            fail(
                f"{relative_path} header mismatch. "
                f"Expected {expected_header}, got {actual_header}"
            )


def validate_examples() -> None:
    for relative_path, expected_version in EXAMPLES.items():
        path = ROOT / relative_path
        if not path.exists():
            fail(f"Missing JSON example: {relative_path}")
        with path.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
        require_keys(data, ["version"], path)
        if data["version"] != expected_version:
            fail(f"{relative_path} has unexpected version {data['version']!r}")

    tags = load_json("examples/phase0/dish-technique-tags.example.json")
    require_keys(tags, ["model", "tags"], ROOT / "examples/phase0/dish-technique-tags.example.json")
    for tag in tags["tags"]:
        require_keys(
            tag,
            ["dish_id", "technique_id", "centrality", "confidence", "model", "rationale"],
            ROOT / "examples/phase0/dish-technique-tags.example.json",
        )
        if tag["centrality"] not in {"primary", "secondary", "supporting"}:
            fail("Dish technique example has invalid centrality")
        if not 0 <= tag["confidence"] <= 1:
            fail("Dish technique example confidence must be between 0 and 1")

    disagreement = load_json("examples/phase0/model-disagreement-report.example.json")
    require_keys(
        disagreement,
        ["models_compared", "disagreements"],
        ROOT / "examples/phase0/model-disagreement-report.example.json",
    )
    if len(disagreement["models_compared"]) < 2:
        fail("Model disagreement example must compare at least two models")

    review_queue = load_json("examples/phase0/review-queue.example.json")
    require_keys(review_queue, ["items"], ROOT / "examples/phase0/review-queue.example.json")

    prerequisite_graph = load_json("examples/phase0/prerequisite-graph.example.json")
    require_keys(
        prerequisite_graph,
        ["edges", "findings"],
        ROOT / "examples/phase0/prerequisite-graph.example.json",
    )


def load_json(relative_path: str) -> dict[str, Any]:
    with (ROOT / relative_path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def validate_no_app_code_yet() -> None:
    app_code_paths = ["app", "src", "pages", "components", "lib"]
    present = [path for path in app_code_paths if (ROOT / path).exists()]
    if present:
        fail(
            "Phase 0 should not contain MVP app code yet. "
            f"Found: {', '.join(present)}"
        )


def main() -> None:
    validate_csv_headers()
    validate_examples()
    validate_no_app_code_yet()
    print("Phase 0 validation passed.")


if __name__ == "__main__":
    main()

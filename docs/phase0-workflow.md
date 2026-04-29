# Phase 0 Workflow

Phase 0 builds the curriculum foundation before any MVP application code. It turns the 50-dish curriculum into reviewed, structured data for Gordon's recommender, briefing generator, debrief flow, and skill-state view.

## Guardrails

- Technique is the unit; dishes are exercises.
- Use one canonical source per dish. Do not synthesize recipes.
- Store curriculum, sources, technique definitions, and prompt text in data or prompt files, not application code.
- Treat Phase 0 as an eval: compare LLM technique tagging against Harry-reviewed ground truth.
- Do not build MVP features until this data has been reviewed.

## Inputs

- `data/curriculum/dishes.csv`: the 50-dish curriculum.
- `data/curriculum/techniques.csv`: the technique taxonomy.
- `data/curriculum/canonical_sources.csv`: one canonical source per dish, plus optional alt/video references.
- `data/curriculum/prerequisites.csv`: prerequisite dish relationships after review.

## Review Sequence

1. Fill `dishes.csv` with the complete curriculum list.
2. Fill `techniques.csv` with the current technique taxonomy.
3. Run two strong LLMs independently against `prompts/phase0/technique-tagging.md`.
4. Validate both outputs against `schemas/phase0/dish-technique-tags.schema.json`.
5. Sort tag outputs by confidence ascending and place the 10 lowest-confidence dishes into the review queue.
6. Compare the two model outputs with `prompts/phase0/model-disagreement.md`.
7. Add the 5 highest-disagreement dishes to the review queue.
8. Run dessert-tag review with `prompts/phase0/dessert-review.md` and include every flagged dessert item in review.
9. Harry reviews the queue and accepts, rejects, or edits tags.
10. Assign canonical sources in `canonical_sources.csv`.
11. Draft prerequisite relationships in `prerequisites.csv`.
12. Sanity-check prerequisite chains with `prompts/phase0/prerequisite-graph.md`.

## Outputs

- Reviewed dish-technique tags with centrality and confidence.
- A disagreement report showing where model outputs diverged.
- A human review queue containing low-confidence, high-disagreement, and dessert-sensitive items.
- A prerequisite graph ready to seed the MVP recommender.

## Acceptance Criteria

- Every dish has at least one central technique tag.
- Every tag has a confidence score and model attribution.
- The 10 lowest-confidence dishes are reviewed.
- The 5 highest-disagreement dishes are reviewed.
- Dessert dishes receive explicit extra review.
- Every dish has exactly one canonical source assignment before briefing work begins.
- The prerequisite graph has no obvious dead ends, cycles, or unexplained jumps in difficulty.

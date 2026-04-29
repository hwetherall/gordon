# Model Disagreement Prompt

## Purpose

Compare two independently generated dish-technique tag outputs and identify where model disagreement should trigger human review.

## Inputs

- Model A output matching `schemas/phase0/dish-technique-tags.schema.json`.
- Model B output matching `schemas/phase0/dish-technique-tags.schema.json`.

## Instructions

- Compare dish by dish.
- Flag missing techniques, extra techniques, centrality mismatches, and large confidence gaps.
- Treat disagreement on primary techniques as more important than disagreement on supporting techniques.
- Do not decide the winner. Produce a review report.

## Required Output

Return JSON that validates against `schemas/phase0/model-disagreement-report.schema.json`.

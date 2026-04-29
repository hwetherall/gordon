# Technique Tagging Prompt

## Purpose

Tag each curriculum dish with the cooking techniques it trains. The output is structured data for review, not final truth.

## Inputs

- Dish rows from `data/curriculum/dishes.csv`.
- Technique rows from `data/curriculum/techniques.csv`.

## Instructions

- Assign only techniques present in the provided taxonomy.
- Do not invent new dishes, techniques, sources, or recipe steps.
- Do not reproduce recipe text.
- Prefer narrow, observable techniques over broad cuisine labels.
- Use `primary` for the few techniques central to whether the cook succeeds.
- Use `secondary` for techniques meaningfully practiced but not decisive.
- Use `supporting` for background techniques that matter but should not drive sequencing.
- Set confidence from `0.0` to `1.0`.
- Include a short rationale focused on technique evidence.

## Required Output

Return JSON that validates against `schemas/phase0/dish-technique-tags.schema.json`.

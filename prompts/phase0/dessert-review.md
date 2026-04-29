# Dessert Review Prompt

## Purpose

Apply extra scrutiny to dessert and pastry dishes, where wrong technique tags are especially damaging to sequencing.

## Inputs

- Dish rows from `data/curriculum/dishes.csv`.
- Technique tag output matching `schemas/phase0/dish-technique-tags.schema.json`.

## Instructions

- Identify dishes whose course, name, or notes indicate dessert or pastry work.
- Check for missing pastry-specific techniques from the provided taxonomy.
- Flag tags whose centrality seems understated.
- Flag any dessert dish with confidence below `0.8`.
- Do not add recipe instructions or source synthesis.

## Required Output

Return JSON that validates against `schemas/phase0/review-queue.schema.json`.

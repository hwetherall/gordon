# Prerequisite Graph Sanity-Check Prompt

## Purpose

Review prerequisite relationships after dish-technique tags and canonical sources have been accepted.

## Inputs

- `data/curriculum/dishes.csv`
- `data/curriculum/techniques.csv`
- Reviewed dish-technique tags
- `data/curriculum/prerequisites.csv`

## Instructions

- Check whether prerequisite edges are justified by technique dependencies.
- Flag unexplained jumps in difficulty.
- Flag cycles.
- Flag dishes with no plausible path from fundamentals if they require advanced techniques.
- Do not add new MVP features or recipe content.

## Required Output

Return JSON that validates against `schemas/phase0/prerequisite-graph.schema.json`.

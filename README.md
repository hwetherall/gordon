# Gordon

Gordon is currently in Phase 0: curriculum and technique-graph preparation before MVP app code.

The project direction lives in `claude.md`. The working rule for this phase is simple: personal product content belongs in data files, not code. The app scaffold, recommender, briefing generator, debrief flow, and skill-state UI should wait until the Phase 0 curriculum data has been reviewed.

## Current Repo Status

- `data/curriculum/` contains templates for Harry's 50-dish curriculum, technique taxonomy, canonical source assignments, and prerequisite graph.
- `schemas/phase0/` defines the structured outputs expected from LLM-assisted tagging and review.
- `examples/phase0/` contains tiny synthetic examples that validate the schemas without committing Gordon's real curriculum.
- `prompts/phase0/` contains prompt specs for the Phase 0 LLM/eval workflow.
- `docs/phase0-workflow.md` describes the exact review order.

## Next Required Input

Fill `data/curriculum/dishes.csv` with the actual 50-dish curriculum list.

After that, fill or review:

- `data/curriculum/techniques.csv`
- `data/curriculum/canonical_sources.csv`
- `data/curriculum/prerequisites.csv`

## Validate Phase 0 Files

Run:

```powershell
python scripts/validate_phase0.py
```

The validator checks required CSV headers, parses schema examples, and confirms the template files remain data-first and app-code-free.

# CLAUDE.md — Gordon

## What Gordon is

Gordon is a technique-aware cooking coach for serious home cooks. It sits on top of a dish curriculum (currently a 50-dish French brasserie progression), models the cook's evolving skill state across underlying techniques, sequences what to cook next based on prerequisite dependencies and current weaknesses, and turns each cook into structured data that sharpens future briefings.

The product loop is: **recommend → brief → cook → debrief → update skill state → recommend again.** Everything we build serves this loop.

## Who it's for

Single-tenant for Harry today. The dishes, canonical sources, skill graph, and voice are tuned to him — a home cook building a brasserie repertoire to feed family and friends.

But Gordon is also a portfolio piece. The discipline that follows: **everything personal lives in data, not code.** Curriculums, dish lists, canonical sources, technique definitions, voice prompts — all rows in tables, never constants. If tempted to write `if dish == "coq_au_vin"` or hardcode "French brasserie" anywhere except a seed file, stop. The N=1 to N=200 jump should be a config change, not a refactor.

## Core principles

**Technique is the unit, not the dish.** The 50 dishes are vehicles for ~20–25 underlying techniques. Mayonnaise teaches emulsion. Coq au vin teaches braising and reduction. Saint-Honoré stacks choux + pastry cream + caramel + piping. The skill graph (techniques with prerequisite dependencies) is the spine. Dishes are exercises.

**One canonical source per dish, mixed teachers.** Pépin, Bocuse, Bourdain's Les Halles, Felicity Cloake, Stella Parks (desserts), David Lebovitz, ChefSteps. Each dish points to one canonical source plus optional alt and technique-deep-dive video. We never combine recipes. Synthesis-from-N-sources produces averaged Frankenstein versions; one good teacher per dish, deeply learned, is the path.

**Skill state is observational, not preferential.** We don't track "Harry likes reduction sauces." We track "Harry's reductions have come out thin twice in a row." Evidence-linked, narrow, derived from cook sessions, not stated preference.

**Coach voice, not chef voice.** Slightly skeptical of ambition, generous about fundamentals, willing to say "you're not ready for that yet." Chef opinions are allowed *inside* briefings (technique-level). The meta-voice across the curriculum is a coach's.

**Evals from day one.** Not at the end. Even simple ones — does the pre-cook briefing flag risks that match what actually went wrong in the debrief? — tracked across cooks. The evals layer is part of the portfolio, not a nice-to-have.

**Structured outputs everywhere.** Schema-validated outputs (Zod / Pydantic-style) for every LLM call that produces data. No freeform JSON parsing. This is the unglamorous backbone of memory systems.

**Don't generalize prematurely.** Gordon is not the Skill Build OS yet. Build Gordon well, cook from it for two months, then extract whatever genuinely-general patterns emerge. Frameworks built before the second use case has shipped are almost always wrong.

## What we're explicitly NOT building

These were considered and rejected. Don't suggest reviving them without strong new reason.

- **Multi-source recipe synthesis.** Killed in design.
- **Decision cards** ("brandy or no brandy?"). Killed. The cook gets one canonical version, briefed well.
- **Flavor preference model.** Not enough data volume. Skill model only.
- **Autonomous web search / recipe ingestion.** Manual canonical source assignment. The ingestion problem is a project-eater.
- **Agent frameworks** (LangGraph, CrewAI, AutoGen). Gordon needs good memory, good extraction, good evals — not agents.
- **Reproducing copyrighted recipes.** Sources are linked, not reproduced. Gordon adds annotations on top — better pedagogically and legally.
- **Other domains** (French language, math, comedy). Off-limits until Phase 2 minimum.

## MVP — the four features

In this order:

1. **Next-cook recommender.** Surfaces 2–3 candidates with skill-graph-grounded rationale.
2. **Briefing generator.** Canonical recipe link + Harry-specific risk annotations + the 2–3 things that will determine whether this cook is good or mediocre.
3. **Debrief flow.** Structured conversation post-cook. Probes specifically (sauce, texture, timing) based on what the briefing flagged. Extracts structured observations from prose.
4. **Skill state view.** What's drilled, what's weak, what's trending up, what's coming up next.

That's it for V1. No more features until all four feel real.

## Tech stack

- **Next.js** (App Router) on **Vercel**
- **Supabase** (Postgres + auth + storage; pgvector for embeddings later)
- **OpenRouter** for LLM calls — keeps model swapping cheap
- **Zod** for structured outputs and runtime validation
- **Evals layer** — start with Braintrust or Langfuse; rolling our own is fine if it ships faster

Frontier additions to push on, beyond the existing comfort stack: a small narrow fine-tune or LoRA on something like "extract structured observations from cook debrief prose." Shipping any fine-tune is a meaningful credential and the data needed for narrow tasks is small. Voice mode (Whisper / OpenAI Realtime / ElevenLabs) for in-cook diagnostics — last in the build order, but worth it for portfolio impact.

## Schema shape (skill-state-centric)

```
techniques        id, name, category
dishes            id, name, level, canonical_source_url, alt_source_url, video_url
dish_techniques   dish_id, technique_id, centrality
prerequisites     prereq_dish_id, dependent_dish_id, rationale
cook_sessions     id, dish_id, cooked_at, overall_rating, briefing_id
briefings         id, session_id, risks_flagged_json, content
debriefs          session_id, prose, structured_observations_json
technique_state   user_id, technique_id, current_level, confidence,
                  last_evidence_session_id, trend
curriculums       id, name, owner_id    -- enables N=200 later
users             id, ...
```

`technique_state` is the heart of the app. Small, queryable, sharpens with every cook. Treat it accordingly.

## Phase 0 — before any MVP code

1. LLM-tag techniques on each of the 50 dishes (centrality + confidence).
2. Sort by confidence ascending. Harry hand-reviews the 10 lowest. Bonus: surface the 5 where two strong models disagreed — disagreement is a better signal than any single model's stated uncertainty.
3. Heavy review on desserts specifically (Harry's flagged weakness; wrong tags hurt most in pastry).
4. Pick canonical source per dish, mixing teachers.
5. Build the prerequisite graph. Sanity-check the chains.

Phase 0 is itself a small evals exercise — measuring an LLM's domain understanding against ground truth Harry builds.

## Working style

Harry values critique over agreement. If a suggestion smells wrong, push back with the reason. If a feature request pulls toward the "explicitly NOT building" list, flag it loudly. If something seems out of scope for V1, say so before implementing.

Don't add features without reason. Don't generalize without justification. Don't synthesize when one source is the right answer.

The main goal: cook well for family and friends, learn AI on the frontier, have fun. If a decision starts pulling away from those, that's the signal something's gone wrong.
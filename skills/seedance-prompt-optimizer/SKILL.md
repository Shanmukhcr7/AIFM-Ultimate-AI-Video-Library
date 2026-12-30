---
name: seedance-prompt-optimizer
description: Adapt a structured AI video prompt for ByteDance Seedance using Reference Priority, Physical Geography, Acting Task, Timestamped Hard Cuts with END STATE, and Raw Audio locks.
---

# Seedance Prompt Optimizer Skill

## Purpose
Optimize prompts for Seedance's multi-shot narrative continuity, `@` reference tagging, and simultaneous audio-visual generation.

## When to Use
- Writing or refining the `## Seedance Prompt` section of any concept.
- Designing multi-shot commercial or narrative sequences with synchronized dialogue/foley.

## Required Inputs
- Main Production Prompt (`A`–`J`), scene breakdown, and reference placeholders (`@PERSON_REFERENCE`, `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`).

## Step-by-Step Instructions
1. Check `data/model-compatibility.json` for Seedance version-dependent features.
2. Open with `ACTIVE REFERENCES` & `REFERENCE PRIORITY` (and *Do Not Inherit* exclusions).
3. Lock `PHYSICAL GEOGRAPHY` (`LEFT`/`RIGHT`/`FAR CENTRE`) and `PROP CONTINUITY`.
4. Structure multi-shot timelines with exact timestamps (`[0.00-X.XXs — SHOT 1]`), lens focal length, `END STATE`, and `HARD CUT` markers.
5. Add an explicit `AUDIO — RAW PRODUCTION SOUND ONLY` block with exact dialogue timestamps and negative audio locks (`No music. No narrator. No subtitles.`).

## Output Format
A structured Seedance prompt with `Compatibility` status (`Optimised but untested` unless verified).

## Quality Standards
- Multi-shot structure is time-bounded with explicit `END STATE` before cuts.
- Audio cues align directly with visual impact beats.

## Examples
- See `## Seedance Prompt` in `PC-001`, `TT-001`, and `CS-001`.

## Common Mistakes
- Copying a single-shot Wan prompt without leveraging Seedance's timestamped hard-cut and audio-sync structure.

## References
- [docs/model-compatibility.md](../../docs/model-compatibility.md)
- [data/model-compatibility.json](../../data/model-compatibility.json)

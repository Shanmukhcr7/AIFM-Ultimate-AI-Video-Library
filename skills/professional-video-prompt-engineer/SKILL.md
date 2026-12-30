---
name: professional-video-prompt-engineer
description: Convert any video concept into a production-grade 10-part prompt (A-J) with Reference Priority, Physical Geography, Acting Task, Material Physics, Timestamped Action Timing with END STATE, Raw Audio, and Continuity Locks.
---

# Professional Video Prompt Engineer Skill

## Purpose
Transform high-level video ideas into production-grade, 10-part AI video prompts and educational walkthroughs using real film-crew directing precision.

## When to Use
- Writing `## Main Production Prompt` and `## How to Generate` for a new concept.
- Upgrading a vague prompt into a controllable, continuity-locked production prompt.

## Required Inputs
- Concept title, duration, format, and required references.
- Scene breakdown and visual hook.

## Step-by-Step Instructions
1. **Define Reference Priority & Do-Not-Inherit Rules:** Explicitly map `@PERSON_REFERENCE`, `@LOCATION_REFERENCE`, `@PRODUCT_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME`, and forbid inheriting grey studio backdrops, panel borders, or sheet poses.
2. **Lock Physical Geography & Prop Continuity:** Assign fixed spatial positions (`LEFT`, `RIGHT`, `FAR CENTRE`, `NEAR SIDE`) and exact prop counts/states.
3. **Write Acting Tasks (for character scenes):** Use `SCENE DIRECTION`, `MOTIVE`, `GOAL`, `OBSTACLE`, `TACTIC`, and `Gaze/Blink Safety` instead of generic emotion adjectives.
4. **Specify Physics & Material Behavior:** Describe weight, fabric creasing, skin/hair follow-through, liquid viscosity, and contact shadows.
5. **Write Timestamped Action Timing with `END STATE`:** Break shots into exact second-by-second beats (`0.00–1.65s — SHOT 1`), specify lens focal lengths (`65–85mm` portraits, `85mm macro`), and state the exact `END STATE` before every `HARD CUT`.
6. **Lock Raw Audio & Continuity Invariants:** Specify room tone, foley, exact dialogue timestamps, negative audio rules, and numbered `Continuity Lock` invariants.

## Output Format
Sections `A`–`J` plus educational sections matching `templates/video-concept-template.md`.

## Quality Standards
- Every physical object, light source, lens, and motion beat is concrete.
- Zero vague phrases like "make it cinematic."
- Negative instructions and continuity locks target real failure modes for that specific scene.

## Examples
- See `categories/01-product-commercials/ideas/PC-001-obsidian-serum-miniature-monolith.md` and `categories/21-cinematic-storytelling/ideas/CS-001-monsoon-platform-last-train.md`.

## Common Mistakes
- Writing one-paragraph prompts that omit physical geography, `END STATE` before cuts, or material physics.
- Allowing character sheets to bleed grey studio backgrounds into the scene.

## References
- [docs/prompt-engineering-guide.md](../../docs/prompt-engineering-guide.md)
- [templates/video-concept-template.md](../../templates/video-concept-template.md)

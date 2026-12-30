---
name: multi-scene-video-planner
description: Break 15s-60s narratives into timestamped multi-shot sequences with END STATE continuity, cutaway protection, and @PREVIOUS_SCENE_LAST_FRAME chaining.
---

# Multi-Scene Video Planner Skill

## Purpose
Structure longer AI videos (`15s`–`60s`) so characters, outfits, props, and geography stay coherent across every cut.

## When to Use
- Any concept >= 15 seconds or multi-location stories.

## Required Inputs
- Story arc, target duration, and character/location references.

## Step-by-Step Instructions
1. Divide the timeline into 5s–8s shots with exact timestamps (`0.00–5.00s`, `5.00–10.00s`).
2. Lock physical geography (`LEFT`, `RIGHT`, `FAR CENTRE`) so cuts never flip screen direction.
3. End every shot with an explicit `END STATE` before each `HARD CUT`.
4. Use cutaways (object close-ups, environment wipes) whenever a prop or vehicle would occlude a character's face.
5. Specify `@PREVIOUS_SCENE_LAST_FRAME` for I2V chaining in Happy Wan and Kling.

## Output Format
Timestamped `Scene Breakdown` + `Action Timing` + `Continuity Lock`.

## Quality Standards
- Zero teleporting props; continuous screen direction across all cuts.

## Examples
- See `CS-001` (30s, 4 shots) and `TT-001` (20s, 4 shots).

## Common Mistakes
- Generating a 30s multi-location story in one unguided clip.

## References
- [docs/prompt-engineering-guide.md](../../docs/prompt-engineering-guide.md)

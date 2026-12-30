---
name: happy-wan-prompt-optimizer
description: Adapt a structured AI video prompt specifically for Happy Wan (Wan 2.1 / Wan 2.2 T2V, I2V, and MoE workflows).
---

# Happy Wan Prompt Optimizer Skill

## Purpose
Tailor production prompts to Happy Wan's Wan-VAE, Image-to-Video anchoring, MoE detail/motion separation, and negative prompt handling.

## When to Use
- Writing or refining the `## Happy Wan Prompt` section of any concept.
- Preparing a prompt for Wan 2.1 / Wan 2.2 ComfyUI or hosted Happy Wan pipelines.

## Required Inputs
- Main Production Prompt (`A`–`J`) and generation format (`T2V`, `I2V`, `First-Last-Frame`).

## Step-by-Step Instructions
1. Check `data/model-compatibility.json` for Happy Wan capabilities.
2. Lead with starting-frame anchoring if using I2V (*"Animate the starting keyframe of..."*).
3. Describe macro-motion and micro-texture clearly (supporting Wan 2.2 MoE high/low-noise experts).
4. Keep each clip focused on 1–2 clean actions (5s–10s blocks; use `@PREVIOUS_SCENE_LAST_FRAME` chaining for longer stories).
5. Include a concise, targeted `Negative prompt:` block.
6. Omit native audio generation cues from the visual prompt (note external audio pairing in `Recommended Settings`).

## Output Format
A cohesive, model-ready Happy Wan prompt + `Compatibility` label (`Optimised but untested` unless verified).

## Quality Standards
- Never invent unsupported Happy Wan parameters.
- Must be meaningfully adapted from the generic prompt (not a copy-paste).

## Examples
- See `## Happy Wan Prompt` in `PC-001` and `FB-001`.

## Common Mistakes
- Cramming 4 scene cuts into one 5-second Wan I2V prompt.
- Relying on native dialogue audio cues in silent base Wan workflows.

## References
- [docs/model-compatibility.md](../../docs/model-compatibility.md)
- [data/model-compatibility.json](../../data/model-compatibility.json)

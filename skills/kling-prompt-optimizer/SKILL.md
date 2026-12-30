---
name: kling-prompt-optimizer
description: Adapt a structured AI video prompt for Kling AI (Motion Control, Omni Reference, Bind Face Subject, and Start/End Frame keyframing) with strict physical continuity.
---

# Kling Prompt Optimizer Skill

## Purpose
Tailor prompts to Kling's strength in realistic human/product motion, Motion Control video driving, `Bind Face Subject`, and Start/End Frame interpolation.

## When to Use
- Writing or refining the `## Kling Prompt` section of any concept.
- Working on character performance, product locking, or before/after Start-End Frame transformations.

## Required Inputs
- Main Production Prompt (`A`–`J`), reference assets, and format (`I2V`, `Motion Control`, `Start/End Frame`).

## Step-by-Step Instructions
1. Check `data/model-compatibility.json` for Kling capabilities.
2. Specify which reference assets are locked (e.g., `@PERSON_REFERENCE` with `Bind Face Subject`, `@PRODUCT_REFERENCE` via Omni Reference) and exclude studio sheet backgrounds.
3. For transformations or controlled arcs, explicitly define Start Frame and End Frame roles.
4. Include material physics (cloth creasing, liquid viscosity, hand contact weight) and `END STATE` targets for each segment.
5. Keep camera instructions clean and physically grounded; avoid contradictory movement commands.

## Output Format
A model-ready Kling prompt with `Compatibility` status (`Optimised but untested` unless verified).

## Quality Standards
- Clear subject-action-camera separation with physical geography preserved.
- Realistic duration and segment chaining for clips > 10s.

## Examples
- See `## Kling Prompt` in `CS-001` and `BA-001`.

## Common Mistakes
- Asking Kling to invent a person's face from scratch across cuts without `Bind Face Subject` or reference locking.

## References
- [docs/model-compatibility.md](../../docs/model-compatibility.md)
- [data/model-compatibility.json](../../data/model-compatibility.json)

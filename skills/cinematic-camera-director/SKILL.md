---
name: cinematic-camera-director
description: Specify physically achievable lenses (24mm-100mm macro), camera heights, deliberate movements, and hard editorial cuts without AI camera clichés.
---

# Cinematic Camera Director Skill

## Purpose
Replace vague "cinematic camera" instructions with exact optical, spatial, and editorial direction.

## When to Use
- Refining Section `E. Cinematography` of any concept prompt.

## Required Inputs
- Scene geography, subject scale, and emotional/commercial goal.

## Step-by-Step Instructions
1. Choose the right focal length: `24–28mm` rectilinear for architecture/locations, `35mm` for tracking/travel, `65–85mm` for human portraits, `85–100mm` for macro food/product.
2. State exact camera height (e.g., `2cm above stone`, `eye-level`, `2.4m above road`).
3. Use deliberate movements (probe glide, dolly, crane arc, gimbal follow, locked tripod) instead of generic push-in/push-out.
4. Use hard editorial cuts with explicit `END STATE` rather than impossible morphing transitions.

## Output Format
Optical & movement specification ready for Section `E` and timestamped `Action Timing`.

## Quality Standards
- Zero contradictory camera instructions; zero digital zoom or artificial shake.

## Examples
- See `PC-001` (85mm macro probe glide) and `CS-001` (65–85mm portrait + 35mm cutaway).

## Common Mistakes
- Combining "locked tripod" and "360 orbital drone sweep" in the same shot.

## References
- [docs/prompt-engineering-guide.md](../../docs/prompt-engineering-guide.md)

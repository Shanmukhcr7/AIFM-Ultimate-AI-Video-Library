---
name: ai-video-troubleshooter
description: Diagnose and fix common AI video generation failures (identity drift, warped labels, flicker, unnatural hands, camera ignoring cues).
---

# AI Video Troubleshooter Skill

## Purpose
Turn failed Pass 1 generations into clean Pass 2 and Pass 3 outputs through targeted prompt and workflow fixes.

## When to Use
- Whenever a generated clip exhibits morphing, flicker, deformed hands, or broken continuity.

## Required Inputs
- The prompt used, model name/version, and observed failure symptom.

## Step-by-Step Instructions
1. Identify the root cause using `docs/troubleshooting.md` (framing too wide, conflicting camera cues, occlusion, missing I2V anchor, or un-erased front face on sheet).
2. Apply the minimal surgical fix (e.g., reduce orbit <= 35°, isolate occlusion into a cutaway, switch to Start/End Frame, or lock negative fill).
3. Document the fix under `Common Mistakes` and `Improvement Tips`.

## Output Format
Diagnosis -> Root Cause -> Updated Prompt Adjustment.

## Quality Standards
- Specific, actionable fix rather than generic "regenerate until lucky."

## Examples
- Fixing face morphing after a passing vehicle by isolating Shot 2 as a dedicated trackside cutaway (`CS-001`).

## Common Mistakes
- Adding 20 unrelated negative keywords instead of fixing the conflicting camera/subject instruction.

## References
- [docs/troubleshooting.md](../../docs/troubleshooting.md)

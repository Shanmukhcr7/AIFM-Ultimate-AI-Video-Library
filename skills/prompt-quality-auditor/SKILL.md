---
name: prompt-quality-auditor
description: Audit any AI video concept file against AIFM's 17-point quality checklist, model honesty rules, and template completeness before committing.
---

# Prompt Quality Auditor Skill

## Purpose
Act as a strict senior creative director and QA reviewer before any concept batch is marked complete.

## When to Use
- After generating or editing any concept file in `categories/*/ideas/`.
- Before opening a Pull Request or updating progress counters.

## Required Inputs
- Path(s) to concept Markdown file(s).

## Step-by-Step Instructions
1. Verify all template sections exist (`Creative Idea` through `Quality Status`, including `A`–`J` in `Main Production Prompt` and all 3 model variants).
2. Check originality: confirm no copied scripts/brands and no fabricated viral stats.
3. Check model honesty: confirm `Model testing status` is `Optimised but untested` unless real test evidence is attached, and confirm Happy Wan / Seedance / Kling prompts are meaningfully adapted.
4. Check educational clarity: can a beginner follow `How to Generate` without guessing?
5. Run the automated validation scripts in `scripts/`.

## Output Format
Pass/Fail audit summary listing exact missing sections, weak instructions, or metadata errors.

## Quality Standards
- Zero tolerance for empty sections, generic one-liners, or fake `Tested` labels.

## Examples
- Auditing `PC-001`, `FB-001`, `TT-001`, `CS-001`, `BA-001` prior to release.

## Common Mistakes
- Approving files where Happy Wan, Seedance, and Kling prompts are word-for-word identical.

## References
- [templates/video-concept-template.md](../../templates/video-concept-template.md)
- [scripts/validate_library.py](../../scripts/validate_library.py)

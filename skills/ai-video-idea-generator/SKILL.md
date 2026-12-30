---
name: ai-video-idea-generator
description: Generate original, diverse, production-feasible AI video concepts for any of the 50 AIFM categories without repetitive variations.
---

# AI Video Idea Generator Skill

## Purpose
Produce genuinely distinct, visually compelling video concepts that match realistic AI video durations and workflows.

## When to Use
- Expanding a category toward its 100-concept target.
- Brainstorming a campaign for a client, student project, or brand.

## Required Inputs
- Target category from `data/categories.json`
- Number of concepts needed (recommended batch: 10–20)
- Optional audience, region, or product focus

## Step-by-Step Instructions
1. Read `categories/<slug>/ideas/` and `data/library-index.json` to see what already exists and prevent duplicates.
2. Vary **subcategories**, **visual hooks**, **durations** (`5s`, `8s`, `10s`, `15s`, `20s`, `30s`, `45s`, `60s`), and **formats** (`T2V`, `I2V`, `Reference-to-Video`, `First-Last-Frame`, `Multi-Shot`).
3. Ensure every concept has a concrete 1–3 second visual hook and clear reference requirements.
4. Output full concept files using `templates/video-concept-template.md`.

## Output Format
Complete Markdown files named `<CODE>-<NNN>-<kebab-slug>.md` inside `categories/<slug>/ideas/`.

## Quality Standards
- No two concepts in a batch may share the same core visual gimmick.
- Durations must fit the story (never force everything into 10 seconds).

## Examples
- Batching `FB-001` (8s filter coffee pour), `FB-002` (15s street chaat macro sizzling), `FB-003` (30s farm-to-roast coffee bean story).

## Common Mistakes
- Generating 10 variations of "product rotating on a pedestal."
- Ignoring what reference images a user would actually need.

## References
- [data/categories.json](../../data/categories.json)
- [templates/video-concept-template.md](../../templates/video-concept-template.md)

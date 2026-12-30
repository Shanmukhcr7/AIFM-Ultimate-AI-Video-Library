---
name: viral-video-research
description: Research real-world viral video formats, hooks, and commercial patterns across platforms and transform them into original AI video concepts with verified attribution.
---

# Viral Video Research Skill

## Purpose
Ground new AI video concepts in real-world creative patterns while strictly avoiding plagiarism or fabricated popularity metrics.

## When to Use
- Starting a new batch of concepts for any of the 50 categories.
- Investigating why a specific commercial or social video format retains attention.

## Required Inputs
- Target category (e.g., `07. Food and Beverage Commercials`)
- Target platform(s) (e.g., Instagram Reels, YouTube Shorts, Behance, Vimeo)

## Step-by-Step Instructions
1. Search publicly accessible creative showcases, cinematography breakdowns, and social format analyses.
2. Extract the **structural technique** (e.g., probe-lens macro, geometric match-cut, lighting flip, occlusion wipe)—never copy scripts, dialogue, or brand assets.
3. Record the exact Source URL and Research Date (`YYYY-MM-DD`).
4. Transform the observed technique into an original concept tailored to AI video generation constraints.
5. Append the entry to `categories/<slug>/references.md`.

## Output Format
Follow `templates/research-template.md` with: Concept Name, Original Research Inspiration, Platform, Source URL, Research Date, Observed Creative Technique, Why the Format Is Interesting, and Original Transformation.

## Quality Standards
- Zero fabricated view counts, likes, or rankings.
- Source URL and date must be present.
- Clear distinction between observed real-world technique and original AI concept.

## Examples
- **Input:** Research macro product commercial trends for Category 01.
- **Output:** Observed probe-lens miniature diorama + 120fps liquid splash -> Transformed into `PC-001: Botanical Serum Miniature Monolith Reveal`.

## Common Mistakes
- Copying an existing brand's exact slogan or shot-for-shot edit.
- Writing "went viral with 10M views" without verified data.

## References
- [docs/research-methodology.md](../../docs/research-methodology.md)
- [templates/research-template.md](../../templates/research-template.md)

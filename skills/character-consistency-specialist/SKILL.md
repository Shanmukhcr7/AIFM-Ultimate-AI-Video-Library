---
name: character-consistency-specialist
description: Prevent facial drift, outfit swaps, and mannequin stares using 3-panel face-erased character sheets, Bind Face Subject, and Gaze/Blink Safety.
---

# Character Consistency Specialist Skill

## Purpose
Maintain identical human (or creature) identity, facial proportions, wardrobe, and natural eye behavior across every shot.

## When to Use
- Multi-shot human stories, AI influencers, personal branding, and UGC ads.

## Required Inputs
- `@PERSON_REFERENCE`, `@OUTFIT_REFERENCE`, and shot list.

## Step-by-Step Instructions
1. Anchor `@PERSON_REFERENCE` with a 3-panel 16:9 sheet where the full-body front face is erased (portrait panel is the single face authority).
2. Add the **Do Not Inherit** clause forbidding grey studio backdrops and sheet poses.
3. Keep portrait lenses at `65mm–85mm` at eye level so facial pixel density stays high.
4. Enforce `Gaze & Blink Safety` and playable `Acting Task` beats.
5. Avoid hands crossing directly in front of the face unless scripted as a dedicated `END STATE` shot.

## Output Format
Reference Priority block + `Gaze & Blink Safety` + `Continuity Lock`.

## Quality Standards
- Zero facial blending, zero jawline/chin compression, zero outfit drift.

## Examples
- See `CS-001` and `ML-001`.

## Common Mistakes
- Leaving two different-sized faces on a character reference sheet.

## References
- [templates/character-sheet-prompt-template.md](../../templates/character-sheet-prompt-template.md)
- [docs/personal-identity-workflow.md](../../docs/personal-identity-workflow.md)

---
name: personal-identity-video-creator
description: Design consent-first personalised AI video workflows using 3-panel 16:9 character sheets (front face erased, back, portrait), @PERSON_REFERENCE priority rules, and Acting Task direction.
---

# Personal Identity Video Creator Skill

## Purpose
Enable creators, founders, and students to place a consistent, consented human identity across multiple locations, outfits, and speaking scenes without facial blending or identity drift.

## When to Use
- Creating character reference sheets (`templates/character-sheet-prompt-template.md`).
- Categories `11` (Personal Branding), `12` (AI Influencer), `13` (AI UGC), `46` (Realistic Identity), `47` (Multi-Location Personalised), or any presenter/character-led concept.

## Required Inputs
- Subject role, target locations, wardrobe, and dialogue/voiceover intent.

## Step-by-Step Instructions
1. **Enforce Consent First:** Remind users to only use their own likeness/voice or explicitly authorized references.
2. **Use the 3-Panel 16:9 Character Sheet Standard:** Front full-body (with face erased into a smooth blank oval), Back full-body, and Right-half Head-and-Shoulders Portrait on a seamless mid-grey backdrop with zero borders/gutters.
3. **Set Reference Priority:** State explicitly in the video prompt that `@PERSON_REFERENCE` controls face, hair, build, and outfit only—and *do not inherit* the grey backdrop, panel divisions, or sheet poses.
4. **Frame with Portrait Lenses:** Use `65mm–85mm` at comfortable eye-level distances, keeping complete heads, hair, ears, jawlines, chins, and shoulders naturally framed.
5. **Apply Gaze & Blink Safety:** Include *"Gaze always engaged in the task — never a frozen, glassy, unfocused stare; natural blink cadence and breathing continue through pauses."*

## Output Format
Character sheet prompt (`templates/character-sheet-prompt-template.md`) or video concept using `@PERSON_REFERENCE` and `@OUTFIT_REFERENCE`.

## Quality Standards
- Zero personal photos or biometric files referenced by real local paths or committed to Git.
- Explicit anti-drift continuity and `END STATE` rules across cuts.

## Examples
- See `CS-001` and `TT-001` for `@PERSON_REFERENCE` and `@OUTFIT_REFERENCE` locking.

## Common Mistakes
- Leaving an un-erased tiny face on the full-body front panel, causing the video model to blend two different face scales.

## References
- [docs/personal-identity-workflow.md](../../docs/personal-identity-workflow.md)
- [templates/character-sheet-prompt-template.md](../../templates/character-sheet-prompt-template.md)
- [SECURITY.md](../../SECURITY.md)

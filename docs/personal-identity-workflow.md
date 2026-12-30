# Personal Identity Workflow Guide

Personalised AI videos allow creators, founders, educators, and clients to appear consistently across multiple scenes and locations without re-shooting every setup.

> **Consent & Ethics Requirement:** Only use your own likeness and voice, or those for which you have explicit, documented permission. Never commit personal photos or biometric audio to Git.

## Standard Placeholders

- `@PERSON_REFERENCE` — Primary 3-panel character identity sheet
- `@OUTFIT_REFERENCE` — Clothing/wardrobe reference
- `@PRODUCT_REFERENCE` — Product held, worn, or demonstrated
- `@LOCATION_REFERENCE` — Target environment/background plate
- `@PREVIOUS_SCENE_LAST_FRAME` — Last frame extracted from the preceding shot for continuity

## The 3-Panel 16:9 Character Sheet Standard

To prevent AI video models from blending or distorting faces across angles, build `@PERSON_REFERENCE` as a single **16:9 seamless studio sheet** containing three panels with **no gutters, borders, frames, or studio equipment**:

1. **Panel 1 (Left Half, First Figure — Front Full-Body):** Full-length front view, neutral pose, **with the face erased into a smooth, blank, softly blurred skin-tone or neutral oval** (no eyes, nose, or mouth). Hair remains visible around it. This ensures the portrait panel is the *only* authoritative face reference in the sheet.
2. **Panel 2 (Left Half, Second Figure — Back Full-Body):** Same scale and ground line, turned 180°, showing back of hair, collar, and outfit.
3. **Panel 3 (Right Half — Head-and-Shoulders Portrait):** Large, sharp eye-level portrait filling the right half, showing exact facial proportions, jawline, chin projection, ears, eyewear, and neck details.

> **Reference Priority Rule:** In your video prompt, explicitly state: *"Use `@PERSON_REFERENCE` for facial identity, hair, build, and outfit only. Do not inherit the grey studio background, panel divisions, reference poses, or photographic layout."*

## Step-by-Step Identity Consistency Workflow

1. **Prepare Clean Reference Images:**
   - Use sharp, evenly lit neutral-white-balance lighting (soft tent-style fill) so skin tone, beard/hair strands, and garment textures remain readable without crushed shadows.
2. **Lock Wardrobe (`@OUTFIT_REFERENCE`):**
   - Keep outfit details identical across every panel and every scene.
3. **Control Camera Distance & Lenses:**
   - Use `65mm–85mm` portrait lenses at comfortable eye-level distances for human close-ups, keeping complete heads, hair, ears, jawlines, and chins naturally framed.
4. **Direct Gaze & Micro-Behavior:**
   - Include a gaze safety line: *"Gaze always engaged in the task — never a frozen, glassy, unfocused stare; natural blink cadence and breathing continue through pauses."*
5. **Chain Scenes Safely:**
   - Extract `@PREVIOUS_SCENE_LAST_FRAME` and re-anchor `@PERSON_REFERENCE` on every new shot rather than extending a single clip indefinitely.

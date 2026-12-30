# SE-043: The Machined Desktop DAC Amp Brass Volume Dial Turn

Category: Smartphone and Electronics Advertisements
Subcategory: Hi-Fi & Desktop Audio
Concept ID: SE-043
Target Audience: Audiophiles, headphone collectors, and music producers aged 24–55
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a warm walnut listening desk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` plugs a braided balanced cable into a gunmetal desktop DAC/amp (`@PRODUCT_REFERENCE`) and turns the heavy satin-brass volume wheel smoothly.

## Creative Objective

Sell analog tactile weight and warm audiophile craftsmanship in a compact digital desk unit.

## Why This Concept Works

Audiophiles are drawn to heavy machined volume pots and balanced metal connectors.

## Visual Hook

Macro shot of a heavy knurled satin-brass volume dial rotating smoothly as an amber vacuum-tube-style glow warms behind the grille.

## Required References

- `@PERSON_REFERENCE`: Audiophile's hand (`@PERSON_REFERENCE`) wearing a warm charcoal flannel shirt cuff.
- `@PRODUCT_REFERENCE`: Compact bead-blasted gunmetal desktop headphone DAC/amplifier (`@PRODUCT_REFERENCE`) with oversized knurled satin-brass volume wheel and 4.4mm balanced headphone jack.
- `@LOCATION_REFERENCE`: Warm walnut listening credenza (`@LOCATION_REFERENCE`) beside open-back planar magnetic headphones resting on a wood stand.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Audiophile's hand (`@PERSON_REFERENCE`) wearing a warm charcoal flannel shirt cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm walnut listening credenza (`@LOCATION_REFERENCE`) beside open-back planar magnetic headphones resting on a wood stand)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact bead-blasted gunmetal desktop headphone DAC/amplifier (`@PRODUCT_REFERENCE`) with oversized knurled satin-brass volume wheel and 4.4mm balanced headphone jack)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm macro as `@PERSON_REFERENCE` seats the gold-plated 4.4mm balanced headphone plug cleanly into the front jack of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` grips the oversized knurled brass volume wheel and rotates it smoothly clockwise.

## Main Production Prompt

### A. Video Objective
Sell analog tactile weight and warm audiophile craftsmanship in a compact digital desk unit.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Audiophile's hand (`@PERSON_REFERENCE`) wearing a warm charcoal flannel shirt cuff interacting naturally with Compact bead-blasted gunmetal desktop headphone DAC/amplifier (`@PRODUCT_REFERENCE`) with oversized knurled satin-brass volume wheel and 4.4mm balanced headphone jack.

### D. Environment, Physical Geography & Prop Continuity
Warm walnut listening credenza (`@LOCATION_REFERENCE`) beside open-back planar magnetic headphones resting on a wood stand. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime on tabletop slider, 24fps, warm intimate shallow focus.

### F. Lighting
Warm 3200K credenza lamp key + subtle warm amber internal LED glow inside top vent grille.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm macro as `@PERSON_REFERENCE` seats the gold-plated 4.4mm balanced headphone plug cleanly into the front jack of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` grips the oversized knurled brass volume wheel and rotates it smoothly clockwise.

### H. Audio
Crisp gold-plated jack snap, silky damped potentiometer turn foley, and warm quiet room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked volume knob, extra headphone jacks, garbled front OLED text, or distorted fingers.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/`, anchoring Scene 2 to `@PREVIOUS_SCENE_LAST_FRAME`.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate `@LOCATION_REFERENCE` using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as `@PREVIOUS_SCENE_LAST_FRAME`, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** `[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

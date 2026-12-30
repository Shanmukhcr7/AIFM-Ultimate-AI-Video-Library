# LB-078: The Heritage Wooden-Handle Umbrella Parisian Balcony

Category: Luxury Brand Commercials
Subcategory: Heritage Rainwear & Lifestyle
Concept ID: LB-078
Target Audience: Classic luxury buyers and European style enthusiasts aged 26–60
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Stepping onto a rain-washed limestone balcony (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` holds a chestnut crook-handle deep-burgundy silk umbrella (`@PRODUCT_REFERENCE`) calmly against gentle drizzle overlooking zinc rooftops.

## Creative Objective

Evoke romantic European rainy-day heritage and hand-built umbrella elegance.

## Why This Concept Works

Deep burgundy umbrella silk + camel trench + wet Paris zinc rooftops is timeless visual poetry.

## Visual Hook

Raindrops pearl cleanly across deep-burgundy silk above wet limestone balconies and zinc rooftops.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a tailored camel trench coat standing by wrought-iron balcony doors.
- `@PRODUCT_REFERENCE`: Hand-built Italian chestnut crook-handle umbrella (`@PRODUCT_REFERENCE`) with deep-burgundy tightly woven silk canopy beading crisp rain.
- `@LOCATION_REFERENCE`: Rain-washed Haussmann-style limestone balcony (`@LOCATION_REFERENCE`) overlooking wet zinc Paris rooftops.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a tailored camel trench coat standing by wrought-iron balcony doors)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Rain-washed Haussmann-style limestone balcony (`@LOCATION_REFERENCE`) overlooking wet zinc Paris rooftops)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-built Italian chestnut crook-handle umbrella (`@PRODUCT_REFERENCE`) with deep-burgundy tightly woven silk canopy beading crisp rain)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm shot framing `@PERSON_REFERENCE` resting one hand on the carved chestnut crook handle of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, raindrops bead cleanly down the taut deep-burgundy silk canopy as she looks calmly across wet rooftops.

## Main Production Prompt

### A. Video Objective
Evoke romantic European rainy-day heritage and hand-built umbrella elegance.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a tailored camel trench coat standing by wrought-iron balcony doors interacting gracefully with Hand-built Italian chestnut crook-handle umbrella (`@PRODUCT_REFERENCE`) with deep-burgundy tightly woven silk canopy beading crisp rain.

### D. Environment, Physical Geography & Prop Continuity
Rain-washed Haussmann-style limestone balcony (`@LOCATION_REFERENCE`) overlooking wet zinc Paris rooftops. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at balcony shoulder height, 24fps.

### F. Lighting
Cool overcast rainy Parisian daylight (5900K) making burgundy silk and camel wool glow softly.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm shot framing `@PERSON_REFERENCE` resting one hand on the carved chestnut crook handle of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, raindrops bead cleanly down the taut deep-burgundy silk canopy as she looks calmly across wet rooftops.

### H. Audio
Gentle steady rain patter on taut silk canopy and quiet distant city rain stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cheap folding clear plastic umbrella, crooked ribs, garbled distant street signs, or distorted hands.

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
- **Why separate sheets first?** Locking fine materials (gold, crystal, cashmere, bridle leather) and architectural light before video generation prevents texture shimmer.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Ultra-smooth motorized slider or stabilized gimbal
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across maison campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form quiet-luxury & heritage maison commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

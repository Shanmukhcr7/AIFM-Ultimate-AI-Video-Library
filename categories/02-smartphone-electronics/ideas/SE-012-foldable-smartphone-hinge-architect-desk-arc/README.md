# SE-012: The Zero-Gap Foldable Hinge Architect Desk Arc

Category: Smartphone and Electronics Advertisements
Subcategory: Foldable Smartphones
Concept ID: SE-012
Target Audience: Mobile productivity buyers, architects, and executives aged 25–48
Recommended Platform: YouTube / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

An architect's hands (`@PERSON_REFERENCE`) open an ultra-thin book-style foldable smartphone (`@PRODUCT_REFERENCE`, screens dark/off to avoid UI text garble) across a sunlit oak drafting table (`@LOCATION_REFERENCE`), demonstrating zero-gap hinge precision.

## Creative Objective

Highlight hinge durability, ultra-thin folded ergonomics, and tactile mechanical precision.

## Why This Concept Works

Slow mechanical unfolding in crisp natural side-light communicates engineering quality instantly without synthetic screen overlays.

## Visual Hook

Macro profile of the foldable smartphone resting closed at razor-thin profile before gliding open smoothly to 180 degrees with zero crease glare.

## Required References

- `@PERSON_REFERENCE`: Architect in her 30s (`@PERSON_REFERENCE`) wearing a charcoal merino crewneck sweater and minimalist silver watch.
- `@PRODUCT_REFERENCE`: Ultra-thin matte-obsidian book-style foldable smartphone (`@PRODUCT_REFERENCE`) with precision micro-knurled titanium spine hinge and dark unlit screens.
- `@LOCATION_REFERENCE`: Sunlit Scandinavian architecture studio oak drafting table (`@LOCATION_REFERENCE`) with rolled linen blueprint tube and ceramic pen cup.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Architect in her 30s (`@PERSON_REFERENCE`) wearing a charcoal merino crewneck sweater and minimalist silver watch)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Scandinavian architecture studio oak drafting table (`@LOCATION_REFERENCE`) with rolled linen blueprint tube and ceramic pen cup)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-thin matte-obsidian book-style foldable smartphone (`@PRODUCT_REFERENCE`) with precision micro-knurled titanium spine hinge and dark unlit screens)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm arc orbit moving from side profile to 45-degree front angle as `@PERSON_REFERENCE` lifts and begins unfolding `@PRODUCT_REFERENCE` smoothly on the oak drafting table.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests the fully opened 180-degree foldable gently onto the drafting table as the camera settles into a clean hero three-quarter composition.

## Main Production Prompt

### A. Video Objective
Highlight hinge durability, ultra-thin folded ergonomics, and tactile mechanical precision.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Architect in her 30s (`@PERSON_REFERENCE`) wearing a charcoal merino crewneck sweater and minimalist silver watch interacting naturally with Ultra-thin matte-obsidian book-style foldable smartphone (`@PRODUCT_REFERENCE`) with precision micro-knurled titanium spine hinge and dark unlit screens.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Scandinavian architecture studio oak drafting table (`@LOCATION_REFERENCE`) with rolled linen blueprint tube and ceramic pen cup. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema prime on smooth motorized arc rail at 24fps, shallow depth of field.

### F. Lighting
Warm morning window key light from camera-left (4800K) + soft neutral bounce fill + crisp specular edge along the titanium spine.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm arc orbit moving from side profile to 45-degree front angle as `@PERSON_REFERENCE` lifts and begins unfolding `@PRODUCT_REFERENCE` smoothly on the oak drafting table.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests the fully opened 180-degree foldable gently onto the drafting table as the camera settles into a clean hero three-quarter composition.

### H. Audio
Subtle mechanical hinge micro-whisper, soft fingertip contact on matte glass, and quiet architectural studio room tone. No music, no dialogue.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid bent screen seam, warped hinge geometry, extra fingers, garbled screen UI text, or flickering wood grain.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\, anchoring Scene 2 to \@PREVIOUS_SCENE_LAST_FRAME\.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate \@LOCATION_REFERENCE\ using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as \@PREVIOUS_SCENE_LAST_FRAME\, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** \[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping \@PREVIOUS_SCENE_LAST_FRAME\ between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

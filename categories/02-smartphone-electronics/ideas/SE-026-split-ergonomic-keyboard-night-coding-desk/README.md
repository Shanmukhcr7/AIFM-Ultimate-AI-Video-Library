# SE-026: The Anodized Split Ergonomic Keyboard Late-Night Studio

Category: Smartphone and Electronics Advertisements
Subcategory: Desk Peripherals & Ergonomics
Concept ID: SE-026
Target Audience: Software engineers, writers, and mechanical keyboard enthusiasts aged 22–44
Recommended Platform: YouTube Shorts / TikTok / Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a calm late-night walnut desk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` types smoothly across a tented CNC-aluminum split keyboard (`@PRODUCT_REFERENCE`) under a warm brass task lamp, showcasing relaxed wrist posture and crisp mechanical acoustics.

## Creative Objective

Showcase ergonomic tenting geometry and premium custom-keyboard acoustics.

## Why This Concept Works

Keyboard enthusiasts buy with their ears and posture awareness; warm night lighting plus crisp thocky keystrokes creates instant appeal.

## Visual Hook

Close-up of fingers typing effortlessly on a tented split aluminum keyboard bathed in warm amber task-lamp light.

## Required References

- `@PERSON_REFERENCE`: Software engineer's hands (`@PERSON_REFERENCE`) with clean natural skin and dark navy knit sweater cuffs.
- `@PRODUCT_REFERENCE`: Two-piece tented CNC-aluminum split mechanical keyboard (`@PRODUCT_REFERENCE`) with matte charcoal PBT keycaps and coiled braided link cable.
- `@LOCATION_REFERENCE`: Warm walnut desk at night (`@LOCATION_REFERENCE`) illuminated by a single warm brass architect task lamp.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Software engineer's hands (`@PERSON_REFERENCE`) with clean natural skin and dark navy knit sweater cuffs)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm walnut desk at night (`@LOCATION_REFERENCE`) illuminated by a single warm brass architect task lamp)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Two-piece tented CNC-aluminum split mechanical keyboard (`@PRODUCT_REFERENCE`) with matte charcoal PBT keycaps and coiled braided link cable)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Slow 50mm lateral glide across `@PRODUCT_REFERENCE` as `@PERSON_REFERENCE`'s fingers type smoothly in natural relaxed wrist alignment.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle push-in onto the left tented aluminum half and coiled cable as fingers pause cleanly on the home row.

## Main Production Prompt

### A. Video Objective
Showcase ergonomic tenting geometry and premium custom-keyboard acoustics.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Software engineer's hands (`@PERSON_REFERENCE`) with clean natural skin and dark navy knit sweater cuffs interacting naturally with Two-piece tented CNC-aluminum split mechanical keyboard (`@PRODUCT_REFERENCE`) with matte charcoal PBT keycaps and coiled braided link cable.

### D. Environment, Physical Geography & Prop Continuity
Warm walnut desk at night (`@LOCATION_REFERENCE`) illuminated by a single warm brass architect task lamp. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at 45-degree overhead desk angle, 24fps, subtle slow lateral glide.

### F. Lighting
Warm 3000K brass task lamp key from camera-left + deep cozy ambient room falloff.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Slow 50mm lateral glide across `@PRODUCT_REFERENCE` as `@PERSON_REFERENCE`'s fingers type smoothly in natural relaxed wrist alignment.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle push-in onto the left tented aluminum half and coiled cable as fingers pause cleanly on the home row.

### H. Audio
Crisp, deep creamy mechanical switch typing foley with subtle warm room tone. No music, no dialogue.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid extra fingers, garbled keycap legends, shifting keyboard halves, or flickering lamp light.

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
- **Duration:** 15 seconds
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

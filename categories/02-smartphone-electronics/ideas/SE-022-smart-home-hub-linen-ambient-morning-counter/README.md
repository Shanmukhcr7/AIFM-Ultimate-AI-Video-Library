# SE-022: The Linen-Wrapped Smart Home Hub Morning Kitchen Counter

Category: Smartphone and Electronics Advertisements
Subcategory: Smart Home Technology
Concept ID: SE-022
Target Audience: Design-conscious homeowners and smart-home adopters aged 28–55
Recommended Platform: YouTube / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In a sunlit modern kitchen (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` walks past the marble island and taps the top of a linen-wrapped smart home hub (`@PRODUCT_REFERENCE`), triggering a subtle warm amber base LED glow.

## Creative Objective

Show smart home technology blending seamlessly into warm interior decor.

## Why This Concept Works

Homeowners reject cold plastic tech on kitchen counters; warm acoustic fabric + subtle ambient glow makes the hub feel like furniture.

## Visual Hook

Morning sunbeams glide across warm acoustic linen fabric as a gentle tap activates a soft warm ambient base glow.

## Required References

- `@PERSON_REFERENCE`: Homeowner (`@PERSON_REFERENCE`) wearing a soft sage cotton lounge sweater.
- `@PRODUCT_REFERENCE`: Compact angled smart home hub (`@PRODUCT_REFERENCE`) wrapped in warm oatmeal acoustic linen fabric with a subtle matte glass face (screen dark/off).
- `@LOCATION_REFERENCE`: Sunlit modern kitchen marble countertop (`@LOCATION_REFERENCE`) beside a ceramic pour-over coffee carafe and oak shelving.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Homeowner (`@PERSON_REFERENCE`) wearing a soft sage cotton lounge sweater)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit modern kitchen marble countertop (`@LOCATION_REFERENCE`) beside a ceramic pour-over coffee carafe and oak shelving)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact angled smart home hub (`@PRODUCT_REFERENCE`) wrapped in warm oatmeal acoustic linen fabric with a subtle matte glass face (screen dark/off))
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 35mm dolly push across the sunlit marble island toward `@PRODUCT_REFERENCE` as `@PERSON_REFERENCE` approaches calmly from frame-left.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps the top linen edge gently, illuminating a subtle warm amber ring along the base of `@PRODUCT_REFERENCE` before stepping back.

## Main Production Prompt

### A. Video Objective
Show smart home technology blending seamlessly into warm interior decor.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Homeowner (`@PERSON_REFERENCE`) wearing a soft sage cotton lounge sweater interacting naturally with Compact angled smart home hub (`@PRODUCT_REFERENCE`) wrapped in warm oatmeal acoustic linen fabric with a subtle matte glass face (screen dark/off).

### D. Environment, Physical Geography & Prop Continuity
Sunlit modern kitchen marble countertop (`@LOCATION_REFERENCE`) beside a ceramic pour-over coffee carafe and oak shelving. Fixed spatial positions throughout.

### E. Cinematography
35mm cinema lens on smooth dolly track, 24fps, calm architectural pacing.

### F. Lighting
Warm morning kitchen sunlight (4600K) streaming across veined marble + soft warm amber base LED accent.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 35mm dolly push across the sunlit marble island toward `@PRODUCT_REFERENCE` as `@PERSON_REFERENCE` approaches calmly from frame-left.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps the top linen edge gently, illuminating a subtle warm amber ring along the base of `@PRODUCT_REFERENCE` before stepping back.

### H. Audio
Soft linen tap, quiet morning kitchen atmosphere, and gentle subtle chime tone. No voiceover, no music.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid garbled display clock text, flickering linen weave, shifting marble veins, or unnatural hand pose.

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

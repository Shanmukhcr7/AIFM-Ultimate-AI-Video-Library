# SE-094: The Fanless Copper-Core NVMe Enclosure Studio Drop

Category: Smartphone and Electronics Advertisements
Subcategory: Storage & Creator Hardware
Concept ID: SE-094
Target Audience: Colorists, 8K video editors, and hardware builders aged 24–48
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a dark slate color-grading desk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lowers a heavy gunmetal-and-copper fanless NVMe enclosure (`@PRODUCT_REFERENCE`) cleanly beside a pro trackball and seats its thick braided cable.

## Creative Objective

Communicate silent thermal engineering and heavy studio-grade hardware permanence.

## Why This Concept Works

Colorists and editors hate whining tiny fans; solid copper-and-gunmetal thermal mass speaks directly to them.

## Visual Hook

Fingertips set a heavy CNC-machined copper-and-gunmetal NVMe brick onto a grading desk—zero noisy fans, pure passive thermal mass.

## Required References

- `@PERSON_REFERENCE`: Editor's hand (`@PERSON_REFERENCE`) wearing a clean black merino sleeve cuff.
- `@PRODUCT_REFERENCE`: Heavy CNC-machined matte-gunmetal & brushed-copper external NVMe SSD enclosure (`@PRODUCT_REFERENCE`) with precision thermal fins and braided Thunderbolt 5 cord.
- `@LOCATION_REFERENCE`: Dark slate color-grading desk (`@LOCATION_REFERENCE`) beside a pro trackball and calibrated reference monitor stand.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Editor's hand (`@PERSON_REFERENCE`) wearing a clean black merino sleeve cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark slate color-grading desk (`@LOCATION_REFERENCE`) beside a pro trackball and calibrated reference monitor stand)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavy CNC-machined matte-gunmetal & brushed-copper external NVMe SSD enclosure (`@PRODUCT_REFERENCE`) with precision thermal fins and braided Thunderbolt 5 cord)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 85mm macro shot as `@PERSON_REFERENCE` sets `@PRODUCT_REFERENCE` firmly onto the dark slate desk with solid metallic weight.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` clicks the thick braided Thunderbolt connector flush into the rear port of `@PRODUCT_REFERENCE`.

## Main Production Prompt

### A. Video Objective
Communicate silent thermal engineering and heavy studio-grade hardware permanence.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Editor's hand (`@PERSON_REFERENCE`) wearing a clean black merino sleeve cuff interacting naturally with Heavy CNC-machined matte-gunmetal & brushed-copper external NVMe SSD enclosure (`@PRODUCT_REFERENCE`) with precision thermal fins and braided Thunderbolt 5 cord.

### D. Environment, Physical Geography & Prop Continuity
Dark slate color-grading desk (`@LOCATION_REFERENCE`) beside a pro trackball and calibrated reference monitor stand. Fixed spatial positions throughout.

### E. Cinematography
85mm macro slider glide at 24fps, crisp metallic edge focus.

### F. Lighting
Cool neutral overhead studio softbox (5500K) + warm copper rim reflection on the rear fins.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 85mm macro shot as `@PERSON_REFERENCE` sets `@PRODUCT_REFERENCE` firmly onto the dark slate desk with solid metallic weight.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` clicks the thick braided Thunderbolt connector flush into the rear port of `@PRODUCT_REFERENCE`.

### H. Audio
Solid weighted rubber-pad desk thud, crisp braided Thunderbolt plug click, and dead-silent room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid spinning fans, RGB rainbow lights, garbled port text, or distorted fingers.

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

- Observed Format: Viral short-form creator & commercial showcase patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

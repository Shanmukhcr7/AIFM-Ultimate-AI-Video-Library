# BS-020: The Refillable Amber Glass Botanical Hand Wash

Category: Beauty and Skincare Advertisements
Subcategory: Luxury Hand & Home Bodycare
Concept ID: BS-020
Target Audience: Design-conscious homeowners and clean-beauty buyers aged 24–58
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit travertine powder room sink (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` presses the brushed-brass pump of an amber glass botanical hand wash (`@PRODUCT_REFERENCE`), lathers lightly under clear running water, and dries on waffle linen.

## Creative Objective

Show refillable amber glass & brass permanence replacing disposable plastic soap bottles.

## Why This Concept Works

Architectural powder-room hand-wash rituals sell both fragrance and interior aesthetic simultaneously.

## Visual Hook

Fingertips press a solid brushed-brass pump—dispensing clear rosemary-and-vetiver botanical gel into sunlit palms.

## Required References

- `@PERSON_REFERENCE`: Host's hands (`@PERSON_REFERENCE`) wearing a clean rolled oatmeal linen cuff.
- `@PRODUCT_REFERENCE`: Heavyweight refillable amber glass botanical hand-wash bottle (`@PRODUCT_REFERENCE`) with brushed-brass metal pump resting on a honed travertine sink tray.
- `@LOCATION_REFERENCE`: Sunlit minimalist travertine powder room (`@LOCATION_REFERENCE`) with unlacquered brass wall tap.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Host's hands (`@PERSON_REFERENCE`) wearing a clean rolled oatmeal linen cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist travertine powder room (`@LOCATION_REFERENCE`) with unlacquered brass wall tap)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavyweight refillable amber glass botanical hand-wash bottle (`@PRODUCT_REFERENCE`) with brushed-brass metal pump resting on a honed travertine sink tray)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` depresses the brushed-brass pump of `@PRODUCT_REFERENCE`, dispensing clear botanical gel onto palm.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rinses light silky lather cleanly beneath the clear brass tap stream.

## Main Production Prompt

### A. Video Objective
Show refillable amber glass & brass permanence replacing disposable plastic soap bottles.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Host's hands (`@PERSON_REFERENCE`) wearing a clean rolled oatmeal linen cuff applying/demonstrating Heavyweight refillable amber glass botanical hand-wash bottle (`@PRODUCT_REFERENCE`) with brushed-brass metal pump resting on a honed travertine sink tray.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist travertine powder room (`@LOCATION_REFERENCE`) with unlacquered brass wall tap. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at sink height, 24fps.

### F. Lighting
Warm crisp morning powder-room window light (4800K) glowing through dark amber glass.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` depresses the brushed-brass pump of `@PRODUCT_REFERENCE`, dispensing clear botanical gel onto palm.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rinses light silky lather cleanly beneath the clear brass tap stream.

### H. Audio
Crisp smooth metal pump press, soothing clear water rinse, and quiet morning room tone. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cheap plastic soap dispenser, overflowing foam suds, garbled paper labels, or distorted fingers.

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

- **Formula:** `[CHARACTER/PRODUCT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking natural skin texture, pore detail, and packaging geometry before video generation prevents plastic skin smoothing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked macro tripod or smooth precision slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/product and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form clean-beauty & skincare commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

# FB-007: The Alphonso Mango & Saffron Clay Kulhad Pour

Category: Food and Beverage Commercials
Subcategory: South Asian Beverages & Heritage
Concept ID: FB-007
Target Audience: Global foodies and Indian café/hospitality buyers aged 18–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit sandstone table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours thick velvety Alphonso mango lassi (`@PRODUCT_REFERENCE`) cleanly into an unglazed terracotta kulhad and scatters crimson saffron threads and green pistachios on top.

## Creative Objective

Celebrate rich tropical mango creaminess paired with authentic earthy clay-cup heritage.

## Why This Concept Works

Golden mango + terracotta clay + crimson saffron + green pistachios creates irresistible color harmony.

## Visual Hook

Thick velvety golden Alphonso mango lassi pours into an earthy terracotta kulhad—finished with crimson saffron strands and emerald pistachios.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) wearing a clean cream cotton sleeve cuff.
- `@PRODUCT_REFERENCE`: Velvety golden Alphonso mango lassi (`@PRODUCT_REFERENCE`) poured thickly into an unglazed terracotta clay kulhad cup and crowned with saffron strands and crushed green pistachios.
- `@LOCATION_REFERENCE`: Sunlit carved sandstone café table (`@LOCATION_REFERENCE`) in warm morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) wearing a clean cream cotton sleeve cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit carved sandstone café table (`@LOCATION_REFERENCE`) in warm morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Velvety golden Alphonso mango lassi (`@PRODUCT_REFERENCE`) poured thickly into an unglazed terracotta clay kulhad cup and crowned with saffron strands and crushed green pistachios)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as thick velvety golden mango lassi (`@PRODUCT_REFERENCE`) pours smoothly into the unglazed terracotta kulhad.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sprinkles delicate crimson saffron threads and crushed emerald pistachios cleanly atop the golden surface.

## Main Production Prompt

### A. Video Objective
Celebrate rich tropical mango creaminess paired with authentic earthy clay-cup heritage.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) wearing a clean cream cotton sleeve cuff preparing/serving Velvety golden Alphonso mango lassi (`@PRODUCT_REFERENCE`) poured thickly into an unglazed terracotta clay kulhad cup and crowned with saffron strands and crushed green pistachios.

### D. Environment, Physical Geography & Prop Continuity
Sunlit carved sandstone café table (`@LOCATION_REFERENCE`) in warm morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at kulhad rim height, 24fps.

### F. Lighting
Warm crisp morning sunlight (4700K) catching rich golden mango sheen and terracotta grain.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as thick velvety golden mango lassi (`@PRODUCT_REFERENCE`) pours smoothly into the unglazed terracotta kulhad.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sprinkles delicate crimson saffron threads and crushed emerald pistachios cleanly atop the golden surface.

### H. Audio
Rich thick creamy pour sound, soft terracotta cup tap, and peaceful morning courtyard birdsong. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid watery pale yellow milk, plastic disposable cup, garbled menu cards, or distorted fingers.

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

- **Formula:** `[CHARACTER/DISH SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking appetizing food texture, crust/liquid viscosity, and tableware geometry before video generation prevents morphing artifacts.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked macro tripod or smooth tabletop slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the food/character and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal menu variations for instant visual consistency.
- Add menu typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form culinary ASMR & specialty food commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

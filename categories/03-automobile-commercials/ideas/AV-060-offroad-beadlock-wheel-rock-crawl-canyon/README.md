# AV-060: The Forged Beadlock Tire Grip Moab Slickrock Crawl

Category: Automobile and Vehicle Commercials
Subcategory: Extreme 4x4 & Rock Crawling
Concept ID: AV-060
Target Audience: Rock crawlers, Jeep/Bronco modifiers, and 4x4 builders aged 22–52
Recommended Platform: YouTube Shorts / TikTok / Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Ascending a steep red sandstone ledge (`@LOCATION_REFERENCE`), an aired-down 37-inch tire on a satin-black forged beadlock wheel (`@PRODUCT_REFERENCE`) flexes its rubber tread lugs deliberately over the rock edge with rock-steady traction.

## Creative Objective

Showcase low-pressure tire sidewall flex and mechanical rock-crawling control.

## Why This Concept Works

Watching aired-down rubber visibly conform around sharp sandstone edges is pure mechanical satisfaction for 4x4 fans.

## Visual Hook

Tight tire-level macro showing an aired-down 37-inch sidewall flexing smoothly as it grips steep red sandstone with zero wheelspin.

## Required References

- `@PRODUCT_REFERENCE`: Heavy-duty satin-black forged beadlock wheel (`@PRODUCT_REFERENCE`) wrapped in aired-down 37-inch mud-terrain tire on a matte-granite 4x4 rig.
- `@LOCATION_REFERENCE`: Steep textured red Moab sandstone slickrock ledge (`@LOCATION_REFERENCE`) in crisp afternoon desert light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Steep textured red Moab sandstone slickrock ledge (`@LOCATION_REFERENCE`) in crisp afternoon desert light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavy-duty satin-black forged beadlock wheel (`@PRODUCT_REFERENCE`) wrapped in aired-down 37-inch mud-terrain tire on a matte-granite 4x4 rig)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as the front tire of `@PRODUCT_REFERENCE` presses deliberately against the vertical sandstone ledge.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, rubber tread lugs flex smoothly around the rock lip and pull the rig steadily upward with zero slip.

## Main Production Prompt

### A. Video Objective
Showcase low-pressure tire sidewall flex and mechanical rock-crawling control.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Heavy-duty satin-black forged beadlock wheel (`@PRODUCT_REFERENCE`) wrapped in aired-down 37-inch mud-terrain tire on a matte-granite 4x4 rig.

### D. Environment, Physical Geography & Prop Continuity
Steep textured red Moab sandstone slickrock ledge (`@LOCATION_REFERENCE`) in crisp afternoon desert light. Fixed spatial positions throughout.

### E. Cinematography
85mm low rock-level tracking pan locked onto the front tire contact patch, 24fps.

### F. Lighting
Warm crisp desert afternoon sun (4500K) grazing red sandstone grit and satin-black beadlock bolts.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as the front tire of `@PRODUCT_REFERENCE` presses deliberately against the vertical sandstone ledge.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, rubber tread lugs flex smoothly around the rock lip and pull the rig steadily upward with zero slip.

### H. Audio
Crisp rubber tread groaning gently against sandstone grip, subtle suspension coil creak, and quiet desert canyon wind. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid spinning smoky tires, melted deformed rim bolts, floating tire off rock, or garbled tire lettering.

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
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and vehicle warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod, tracking rig, or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/vehicle and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & automotive commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

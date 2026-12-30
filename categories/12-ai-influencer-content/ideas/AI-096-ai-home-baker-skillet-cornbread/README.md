# AI-096: The AI Home-Baker Cast-Iron Skillet Cornbread Tip

Category: AI Influencer Content
Subcategory: Culinary & Baking Personas
Concept ID: AI-096
Target Audience: Home cooks and comfort-food bakers aged 22–58
Recommended Platform: Instagram Reels / TikTok / Pinterest Watch (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI home-baker persona (`@PERSON_REFERENCE`) stands behind a warm kitchen counter beside a cool, stationary matte-black 10-inch cast-iron skillet (`@PRODUCT_REFERENCE`), sharing why pouring cornbread batter into a cold pan gives pale edges—while preheating the skillet in the oven gives a golden, crispy crunch.

## Creative Objective

Grow `@PERSON_REFERENCE` as a warm, practical home-baking storyteller.

## Why This Concept Works

Golden crispy-crust skillet cornbread is a beloved comfort-food secret. Keeping the skillet cool and stationary on a wooden trivet avoids hot-oil splatter artifacts.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the wooden trivet lightly beside `@PRODUCT_REFERENCE` while saying: "If your homemade cornbread comes out soft and pale on the edges, stop pouring batter into a cold pan."

## Required References

- `@PERSON_REFERENCE`: Warm, cheerful 31-year-old home baker with friendly smile and rolled sleeves.
- `@VOICE_REFERENCE`: Warm, welcoming home-baker voice sample.
- `@PRODUCT_REFERENCE`: Seasoned matte-black 10-inch cast-iron skillet resting stationary on a wooden counter trivet.
- `@OUTFIT_REFERENCE`: Soft oatmeal linen baker's apron over a forest-green tee.
- `@LOCATION_REFERENCE`: Warm sunlit farmhouse kitchen with oak counter and soft-focus pale tile behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Warm, cheerful 31-year-old home baker with friendly smile and rolled sleeves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit farmhouse kitchen with oak counter and soft-focus pale tile behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Seasoned matte-black 10-inch cast-iron skillet resting stationary on a wooden counter trivet); `@OUTFIT_REFERENCE` (Soft oatmeal linen baker's apron over a forest-green tee)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot behind the counter. `@PRODUCT_REFERENCE` rests stationary at lower-right; `@PERSON_REFERENCE` taps the trivet lightly and delivers the cold-pan hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smiles warmly and delivers the preheated-skillet sizzle payoff.

## Main Production Prompt

### A. Video Objective
Grow `@PERSON_REFERENCE` as a warm, practical home-baking storyteller.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Warm, cheerful 31-year-old home baker with friendly smile and rolled sleeves.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit farmhouse kitchen with oak counter and soft-focus pale tile behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 35mm equivalent lens on a locked tripod angled slightly across the counter.

### F. Lighting
Bright morning window daylight from camera-left highlighting the matte cast-iron skillet.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot behind the counter. `@PRODUCT_REFERENCE` rests stationary at lower-right; `@PERSON_REFERENCE` taps the trivet lightly and delivers the cold-pan hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smiles warmly and delivers the preheated-skillet sizzle payoff.

### H. Audio
"If your homemade cornbread comes out soft and pale on the edges, stop pouring batter into a cold pan. Preheat your cast-iron skillet first—instant crispy golden crust."

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, smoke or sizzling oil splatter, skillet shifting, or lip-sync drift.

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
- **Duration:** 15 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-30; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

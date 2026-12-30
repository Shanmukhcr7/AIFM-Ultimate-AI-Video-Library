# FC-053: The Olive Cotton-Ripstop Utility Cargo Ankle Cinch

Category: Fashion and Clothing Advertisements
Subcategory: Streetwear & Utility Apparel
Concept ID: FC-053
Target Audience: Streetwear & gorpcore buyers aged 16–38
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Sitting briefly on sunlit concrete steps (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pulls the internal bungee toggle at the hem of olive cotton-ripstop cargo pants (`@PRODUCT_REFERENCE`) and snaps the cord lock snug above trail sneakers.

## Creative Objective

Show convertible hem silhouette and articulated knee-dart mobility.

## Why This Concept Works

Converting wide-leg cargos to tapered stacks in one toggle pull is a top streetwear styling hook.

## Visual Hook

Fingertips pull a crisp bungee ankle toggle on olive ripstop cargos—converting wide straight hems into a clean tapered sneaker stack.

## Required References

- `@PERSON_REFERENCE`: Creator (`@PERSON_REFERENCE`) wearing trail-runner sneakers and a clean heavyweight charcoal hoodie.
- `@PRODUCT_REFERENCE`: Relaxed-taper olive-drab Japanese cotton-ripstop cargo trousers (`@PRODUCT_REFERENCE`) with articulated knee darts, bellows pockets, and bungee-cord ankle toggles.
- `@LOCATION_REFERENCE`: Sunlit brutalist concrete skate-park steps (`@LOCATION_REFERENCE`) in crisp afternoon light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator (`@PERSON_REFERENCE`) wearing trail-runner sneakers and a clean heavyweight charcoal hoodie)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit brutalist concrete skate-park steps (`@LOCATION_REFERENCE`) in crisp afternoon light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Relaxed-taper olive-drab Japanese cotton-ripstop cargo trousers (`@PRODUCT_REFERENCE`) with articulated knee darts, bellows pockets, and bungee-cord ankle toggles)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm shot as `@PERSON_REFERENCE` reaches down to the loose straight hem of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pulls the bungee cord taut and clicks the toggle lock cleanly, stacking the olive hem neatly above the sneaker.

## Main Production Prompt

### A. Video Objective
Show convertible hem silhouette and articulated knee-dart mobility.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Creator (`@PERSON_REFERENCE`) wearing trail-runner sneakers and a clean heavyweight charcoal hoodie wearing/styling Relaxed-taper olive-drab Japanese cotton-ripstop cargo trousers (`@PRODUCT_REFERENCE`) with articulated knee darts, bellows pockets, and bungee-cord ankle toggles.

### D. Environment, Physical Geography & Prop Continuity
Sunlit brutalist concrete skate-park steps (`@LOCATION_REFERENCE`) in crisp afternoon light. Fixed spatial positions throughout.

### E. Cinematography
50mm low step-level cinema lens, 24fps, crisp ripstop micro-grid focus.

### F. Lighting
Crisp afternoon sunlight (5000K) grazing olive ripstop grid texture and concrete steps.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm shot as `@PERSON_REFERENCE` reaches down to the loose straight hem of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pulls the bungee cord taut and clicks the toggle lock cleanly, stacking the olive hem neatly above the sneaker.

### H. Audio
Crisp spring-loaded plastic cord-lock click, dry cotton ripstop rustle, and quiet afternoon street air. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny thin polyester track pants, extra pockets, tangled long cords, or distorted sneakers.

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

- **Formula:** `[CHARACTER/GARMENT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking garment drape, weave texture, and talent likeness before video generation prevents fabric morphing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Gimbal tracking or smooth motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/garment and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal lookbook variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form editorial fashion & luxury apparel commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

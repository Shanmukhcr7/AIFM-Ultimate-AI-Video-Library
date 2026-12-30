# FC-007: The Matte-Olive 3-Layer Shell Jacket Storm-Hood Cinch

Category: Fashion and Clothing Advertisements
Subcategory: Gorpcore & Technical Outerwear
Concept ID: FC-007
Target Audience: Urban gorpcore buyers and alpine hikers aged 18–42
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing in steady misty rain (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pulls the matte-olive storm hood (`@PRODUCT_REFERENCE`) smoothly up over their head and zips the waterproof chest collar shut as droplets bead off cleanly.

## Creative Objective

Showcase crisp DWR water-beading performance and structured storm-hood engineering.

## Why This Concept Works

Rain beading off matte technical olive shell against dark misty basalt defines modern gorpcore appeal.

## Visual Hook

Tight hood-brim macro showing mountain rain beading cleanly off matte-olive DWR membrane while a gloved hand cinches the storm cord.

## Required References

- `@PERSON_REFERENCE`: Hiker (`@PERSON_REFERENCE`) standing calmly in steady drizzle.
- `@PRODUCT_REFERENCE`: Architectural matte-olive 3-layer waterproof hardshell jacket (`@PRODUCT_REFERENCE`) with taped waterproof AquaGuard front zip and structured wire-brim storm hood.
- `@LOCATION_REFERENCE`: Misty basalt waterfall overlook trail in steady mountain rain (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hiker (`@PERSON_REFERENCE`) standing calmly in steady drizzle)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty basalt waterfall overlook trail in steady mountain rain (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Architectural matte-olive 3-layer waterproof hardshell jacket (`@PRODUCT_REFERENCE`) with taped waterproof AquaGuard front zip and structured wire-brim storm hood)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 50mm close-up as `@PERSON_REFERENCE` pulls the structured wire-brim hood of `@PRODUCT_REFERENCE` smoothly forward against steady rain.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` zips the AquaGuard chest zipper smoothly up to the chin guard as water beads roll cleanly off the shoulder.

## Main Production Prompt

### A. Video Objective
Showcase crisp DWR water-beading performance and structured storm-hood engineering.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Hiker (`@PERSON_REFERENCE`) standing calmly in steady drizzle wearing/styling Architectural matte-olive 3-layer waterproof hardshell jacket (`@PRODUCT_REFERENCE`) with taped waterproof AquaGuard front zip and structured wire-brim storm hood.

### D. Environment, Physical Geography & Prop Continuity
Misty basalt waterfall overlook trail in steady mountain rain (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at collar height, 24fps, crisp raindrop focus.

### F. Lighting
Cool overcast mountain storm light (6200K) making crystal raindrops pop against matte-olive nylon.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 50mm close-up as `@PERSON_REFERENCE` pulls the structured wire-brim hood of `@PRODUCT_REFERENCE` smoothly forward against steady rain.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` zips the AquaGuard chest zipper smoothly up to the chin guard as water beads roll cleanly off the shoulder.

### H. Audio
Crisp waterproof zipper zip-up sound, steady rain patter on crisp nylon shell, and distant waterfall hush. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid soaked wet dark cloth blotches, crooked broken zipper, garbled jacket logos, or distorted hands.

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

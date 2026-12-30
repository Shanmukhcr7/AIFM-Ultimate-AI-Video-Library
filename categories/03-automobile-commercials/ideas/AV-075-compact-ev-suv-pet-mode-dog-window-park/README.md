# AV-075: The Climate-Safe EV Pet-Mode Dog Lounge Backseat

Category: Automobile and Vehicle Commercials
Subcategory: EV Lifestyle & Pet-Friendly
Concept ID: AV-075
Target Audience: Pet owners, urban families, and EV crossover buyers aged 24–52
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parked calmly on a tree-lined street (`@LOCATION_REFERENCE`), a pearl-ivory electric crossover (`@PRODUCT_REFERENCE`) keeps its rear cabin cool and tranquil as a relaxed golden retriever looks calmly out through clear side glass.

## Creative Objective

Highlight climate-controlled EV Pet Mode peace of mind.

## Why This Concept Works

Dog owners immediately connect emotionally with a calm, cool backseat sanctuary on sunny errands.

## Visual Hook

A calm golden retriever rests comfortably inside an air-conditioned EV backseat while cool-breeze vents keep the cabin serene.

## Required References

- `@PRODUCT_REFERENCE`: Spacious pearl-ivory electric crossover (`@PRODUCT_REFERENCE`) with durable quilted charcoal rear pet liner and clear panoramic side glass.
- `@LOCATION_REFERENCE`: Shady tree-lined sunlit neighborhood coffee street (`@LOCATION_REFERENCE`) with soft afternoon breeze.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Shady tree-lined sunlit neighborhood coffee street (`@LOCATION_REFERENCE`) with soft afternoon breeze)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Spacious pearl-ivory electric crossover (`@PRODUCT_REFERENCE`) with durable quilted charcoal rear pet liner and clear panoramic side glass)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm side push-in toward the clear rear window of `@PRODUCT_REFERENCE` showing the calm golden retriever resting comfortably on quilted charcoal upholstery.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the golden retriever tilts its head gently toward a passing butterfly outside while resting contentedly in cool cabin calm.

## Main Production Prompt

### A. Video Objective
Highlight climate-controlled EV Pet Mode peace of mind.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Spacious pearl-ivory electric crossover (`@PRODUCT_REFERENCE`) with durable quilted charcoal rear pet liner and clear panoramic side glass.

### D. Environment, Physical Geography & Prop Continuity
Shady tree-lined sunlit neighborhood coffee street (`@LOCATION_REFERENCE`) with soft afternoon breeze. Fixed spatial positions throughout.

### E. Cinematography
50mm exterior side-window cinema lens pushing gently closer, 24fps.

### F. Lighting
Soft dappled afternoon tree shade (5000K) across pearl-ivory paint and clear glass.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm side push-in toward the clear rear window of `@PRODUCT_REFERENCE` showing the calm golden retriever resting comfortably on quilted charcoal upholstery.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the golden retriever tilts its head gently toward a passing butterfly outside while resting contentedly in cool cabin calm.

### H. Audio
Soft whisper-quiet electric climate compressor hum outside and gentle afternoon street leaves rustle. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid distressed panting dog, garbled window sticker text, distorted dog anatomy, or extra paws.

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

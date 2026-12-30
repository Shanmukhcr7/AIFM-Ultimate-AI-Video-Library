# SE-008: The 4K Pocket Gimbal Camera Tabletop Precision Reveal

Category: Smartphone and Electronics Advertisements
Subcategory: Creator Cameras & Gimbals
Concept ID: SE-008
Target Audience: Vloggers, travel creators, and solo filmmakers aged 18–40
Recommended Platform: TikTok / YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing upright on a sleek matte-slate studio surface (`@LOCATION_REFERENCE`), a palm-sized 3-axis stabilized 4K pocket gimbal camera (`@PRODUCT_REFERENCE`) executes a single smooth, robotic 30-degree pan-and-tilt lens calibration nod under crisp studio rim lighting.

## Creative Objective

Demonstrate motorized 3-axis gimbal smoothness and ultra-compact pocket size.

## Why This Concept Works

Watching a tiny gimbal head smoothly level itself looks futuristic and immediately explains what the product does.

## Visual Hook

Tight close-up as the miniature 3-axis gimbal camera head performs a silky, silent calibration nod toward the lens.

## Required References

- `@PRODUCT_REFERENCE`: Palm-sized matte-black 3-axis pocket gimbal camera with compact wide-angle lens and dark flip screen.
- `@LOCATION_REFERENCE`: Minimalist matte-slate studio tabletop with soft-focus cool charcoal background.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist matte-slate studio tabletop with soft-focus cool charcoal background)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Palm-sized matte-black 3-axis pocket gimbal camera with compact wide-angle lens and dark flip screen)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Medium-close 50mm shot as the miniature gimbal head executes one smooth, controlled 30-degree pan-and-level motion.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, slow push-in locking cleanly onto the stabilized tiny camera lens.

## Main Production Prompt

### A. Video Objective
Demonstrate motorized 3-axis gimbal smoothness and ultra-compact pocket size.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Palm-sized matte-black 3-axis pocket gimbal camera with compact wide-angle lens and dark flip screen.

### D. Environment, Physical Geography & Prop Continuity
Minimalist matte-slate studio tabletop with soft-focus cool charcoal background. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens on a locked/slow-push rig, 24fps.

### F. Lighting
Clean cool-white studio key light from camera-left with subtle cyan-white edge rim light.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Medium-close 50mm shot as the miniature gimbal head executes one smooth, controlled 30-degree pan-and-level motion.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, slow push-in locking cleanly onto the stabilized tiny camera lens.

### H. Audio
Whisper-quiet precision micro-servo hum and clean studio room tone. No dialogue, no music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid gimbal arm snapping or spinning wildly, garbled screen UI text, or wobbling base.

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

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-30; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

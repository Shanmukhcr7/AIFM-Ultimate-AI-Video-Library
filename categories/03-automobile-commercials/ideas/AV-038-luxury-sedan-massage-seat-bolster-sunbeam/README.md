# AV-038: The Perforated Ivory Leather Executive Rear Lounge

Category: Automobile and Vehicle Commercials
Subcategory: Executive Sedans & Luxury
Concept ID: AV-038
Target Audience: Chauffeur-driven executives and flagship sedan buyers aged 35–65
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a serene flagship sedan rear cabin (`@LOCATION_REFERENCE`), a perforated ivory Nappa leather lounge seat (`@PRODUCT_REFERENCE`) reclines smoothly backward while its powered calf rest rises quietly in warm afternoon sunbeams.

## Creative Objective

Sell first-class rear-cabin serenity and supple perforated leather craftsmanship.

## Why This Concept Works

Slow motorized seat recline bathed in warm afternoon light communicates silent sanctuary effortlessly.

## Visual Hook

Warm golden sunbeams glide gently across perforated ivory Nappa leather as an executive rear lounge seat reclines smoothly.

## Required References

- `@PRODUCT_REFERENCE`: Sculpted perforated ivory Nappa leather rear executive lounge seat (`@PRODUCT_REFERENCE`) with plush suede headrest pillow and brushed-metal recline trim.
- `@LOCATION_REFERENCE`: Quiet sunlit architectural flagship sedan rear cabin (`@LOCATION_REFERENCE`) looking out onto blurred autumn tree-lined boulevard.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet sunlit architectural flagship sedan rear cabin (`@LOCATION_REFERENCE`) looking out onto blurred autumn tree-lined boulevard)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted perforated ivory Nappa leather rear executive lounge seat (`@PRODUCT_REFERENCE`) with plush suede headrest pillow and brushed-metal recline trim)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm interior glide across the plush suede headrest pillow and diamond-perforated ivory backrest of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the backrest reclines smoothly backward by 15 degrees as the matching calf support rises silently.

## Main Production Prompt

### A. Video Objective
Sell first-class rear-cabin serenity and supple perforated leather craftsmanship.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sculpted perforated ivory Nappa leather rear executive lounge seat (`@PRODUCT_REFERENCE`) with plush suede headrest pillow and brushed-metal recline trim.

### D. Environment, Physical Geography & Prop Continuity
Quiet sunlit architectural flagship sedan rear cabin (`@LOCATION_REFERENCE`) looking out onto blurred autumn tree-lined boulevard. Fixed spatial positions throughout.

### E. Cinematography
50mm interior cinema lens on gentle lateral slider across the rear door opening, 24fps.

### F. Lighting
Warm 4300K afternoon boulevard sunbeams filtering through softly tinted side glass.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm interior glide across the plush suede headrest pillow and diamond-perforated ivory backrest of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the backrest reclines smoothly backward by 15 degrees as the matching calf support rises silently.

### H. Audio
Whisper-quiet brushless seat actuator hum and deep insulated cabin stillness. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked leather seams, garbled armrest touchscreen UI, extra pillows spawning, or jerky seat motion.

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

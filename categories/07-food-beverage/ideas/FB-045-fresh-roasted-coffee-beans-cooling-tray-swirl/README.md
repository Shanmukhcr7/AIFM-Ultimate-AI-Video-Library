# FB-045: The Small-Batch Roasted Coffee Beans Cooling Tray

Category: Food and Beverage Commercials
Subcategory: Specialty Coffee Roastery
Concept ID: FB-045
Target Audience: Specialty coffee subscribers and roasters aged 22–58
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit artisan coffee roastery (`@LOCATION_REFERENCE`), brushed-brass cooling paddles turn calmly through thousands of freshly roasted chestnut-brown Arabica beans (`@PRODUCT_REFERENCE`), tumbling them smoothly in warm morning sunbeams.

## Creative Objective

Show small-batch craft roasting freshness and natural chestnut roast tone (not burnt black).

## Why This Concept Works

Rotating cooling-tray coffee beans deliver hypnotic visual and audio texture.

## Visual Hook

Brushed-brass cooling paddles sweep slowly through thousands of freshly roasted chestnut-brown Arabica beans—audible dry bean cascade.

## Required References

- `@PRODUCT_REFERENCE`: Freshly roasted satin-chestnut whole Arabica coffee beans (`@PRODUCT_REFERENCE`) tumbling smoothly beneath rotating brushed-brass cooling paddles.
- `@LOCATION_REFERENCE`: Sunlit artisan coffee roastery brick floor (`@LOCATION_REFERENCE`) with warm morning window light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (food/beverage texture-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit artisan coffee roastery brick floor (`@LOCATION_REFERENCE`) with warm morning window light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Freshly roasted satin-chestnut whole Arabica coffee beans (`@PRODUCT_REFERENCE`) tumbling smoothly beneath rotating brushed-brass cooling paddles)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm close-up as fresh roasted beans cascade gently out into the perforated brass cooling tray (`@PRODUCT_REFERENCE`).
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the brushed-brass arms sweep steadily through `@PRODUCT_REFERENCE`, tumbling crisp chestnut beans smoothly.

## Main Production Prompt

### A. Video Objective
Show small-batch craft roasting freshness and natural chestnut roast tone (not burnt black).

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Freshly roasted satin-chestnut whole Arabica coffee beans (`@PRODUCT_REFERENCE`) tumbling smoothly beneath rotating brushed-brass cooling paddles.

### D. Environment, Physical Geography & Prop Continuity
Sunlit artisan coffee roastery brick floor (`@LOCATION_REFERENCE`) with warm morning window light. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens angled 45 degrees above the rotating cooling drum, 24fps.

### F. Lighting
Warm 4500K morning roastery window light grazing satin chestnut beans and brushed brass paddles.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm close-up as fresh roasted beans cascade gently out into the perforated brass cooling tray (`@PRODUCT_REFERENCE`).
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the brushed-brass arms sweep steadily through `@PRODUCT_REFERENCE`, tumbling crisp chestnut beans smoothly.

### H. Audio
Crisp unmistakable dry roasted coffee bean cascade rattle and steady quiet roastery motor hum. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid burnt oily black charcoal beans, smoky billowing fire, garbled roaster decals, or shaky camera.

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

# SP-031: The Motocross Knobby Tire Clay Berm Dirt Roost

Category: Sports Commercials
Subcategory: Motorsport & Speed
Concept ID: SP-031
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Motocross riders and motorsport action fans aged 16–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sculpted red-clay hillside berm at sunset (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` rails a deep dirt corner, throwing backlit red-clay roost off the rear knobby tire (`@PRODUCT_REFERENCE`).

## Visual Hook

Handlebars dip inches from red clay—while a spinning knobby rear tire throws a massive golden roost fan skyward.

## Creative Objective

Capture visceral dirt-bike cornering lean and raw roost spectacle.

## Why This Concept Works

Golden-hour red-clay roost fans remain motorsport's cleanest action shot.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Motocross rider (`@PERSON_REFERENCE`) wearing matte-black helmet, goggles, and dark jersey dragging inside boot low
- `@PRODUCT_REFERENCE` (required): Lightweight dirt-bike rear knobby tire (`@PRODUCT_REFERENCE`) throwing a massive fan of golden-lit red clay roost
- `@LOCATION_REFERENCE` (required): Sculpted red-clay hillside motocross track berm (`@LOCATION_REFERENCE`) at golden sunset
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Motocross rider (`@PERSON_REFERENCE`) wearing matte-black helmet, goggles, and dark jersey dragging inside boot low)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sculpted red-clay hillside motocross track berm (`@LOCATION_REFERENCE`) at golden sunset)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Lightweight dirt-bike rear knobby tire (`@PRODUCT_REFERENCE`) throwing a massive fan of golden-lit red clay roost)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–4s):
Duration: 4 seconds.
0–4s: Low 50mm view of banked red clay berm (`@LOCATION_REFERENCE`) as rider drops sharply into frame.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, throttle cracks open throwing massive backlit roost spray off `@PRODUCT_REFERENCE`.

## Main Production Prompt

### A. Video Objective
Capture visceral dirt-bike cornering lean and raw roost spectacle.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Motocross rider (`@PERSON_REFERENCE`) wearing matte-black helmet, goggles, and dark jersey dragging inside boot low. Lightweight dirt-bike rear knobby tire (`@PRODUCT_REFERENCE`) throwing a massive fan of golden-lit red clay roost.

### D. Environment, Physical Geography & Prop Continuity
Sculpted red-clay hillside motocross track berm (`@LOCATION_REFERENCE`) at golden sunset. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm prime low on outside of banked dirt berm tracking sharp lean, 24fps.

### F. Lighting
Warm 3700K golden sunset backlighting towering clay dust and flying clods.

### G. Motion, Physics & Action Timing
0–4s: Low 50mm view of banked red clay berm (`@LOCATION_REFERENCE`) as rider drops sharply into frame. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, throttle cracks open throwing massive backlit roost spray off `@PRODUCT_REFERENCE`.

### H. Audio
Crisp punchy four-stroke dirt-bike exhaust bark and gravel clay spray. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid crashing high-side tumble, wobbly oval wheels, garbled fake bike numbers, or distorted helmet.

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 4s / 4s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

## How to Generate

1. Generate or stage `@LOCATION_REFERENCE` first using [location-sheet.md](prompts/location/location-sheet.md) with zero people or hero clutter.
2. Generate `@PRODUCT_REFERENCE` / talent sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
3. Run [scene-01.md](prompts/scenes/scene-01.md) using Image-to-Video / Reference-to-Video.
4. Export the crisp last frame of Scene 1 as `@PREVIOUS_SCENE_LAST_FRAME` and run [scene-02.md](prompts/scenes/scene-02.md).
5. Always obtain explicit written consent before using any real person's likeness or cloned voice (`@PERSON_REFERENCE` / `@VOICE_REFERENCE`).

## Prompt Engineering Breakdown

- **Reference Separation:** Locking `@LOCATION_REFERENCE` independently from `@PRODUCT_REFERENCE` prevents set geometry from warping when camera movement begins.
- **Last-Frame Chaining:** `@PREVIOUS_SCENE_LAST_FRAME` eliminates jarring exposure jumps between Scene 1 and Scene 2.
- **Raw Audio Discipline:** Explicit foley and ambient room tone prevent synthetic stock-music hallucinations.

## Common Mistakes

- Overcrowding the first prompt with multiple camera moves at once.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` when transitioning to Scene 2, causing lighting or prop drift.
- Leaving negative constraints generic instead of targeting category-specific failure modes.

## Improvement Tips

- If motion feels rushed, trim secondary background action and emphasize 24fps 180-degree shutter smoothness.
- If texture softens on the hero subject, tighten the lens focal length description and anchor with a cleaner keyframe still.

## Research References

- Inspired by 2026 golden-hour motocross red clay berm roost TikTok. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

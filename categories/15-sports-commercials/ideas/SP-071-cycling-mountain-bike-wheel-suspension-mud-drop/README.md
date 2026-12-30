# SP-071: The Enduro Mountain Bike Rock-Garden Drop Compression

Category: Sports Commercials
Subcategory: Board, Surf & Extreme Sports
Concept ID: SP-071
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Downhill MTB riders and suspension brands aged 16–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Down a misty granite mountain trail (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` drops cleanly off a four-foot rock shelf while gold-anodized fork suspension (`@PRODUCT_REFERENCE`) absorbs impact smoothly.

## Visual Hook

Gold-anodized fork stanchions swallow a four-foot granite rock drop—keeping knobby front rubber glued to mossy trail.

## Creative Objective

Showcase plush suspension engineering and rough-terrain control.

## Why This Concept Works

Close-up suspension compression shots sell mountain bike hardware brilliantly.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Enduro rider (`@PERSON_REFERENCE`) wearing full-face helmet dropping cleanly off jagged granite shelf
- `@PRODUCT_REFERENCE` (required): Gold-anodized upside-down mountain bike front fork (`@PRODUCT_REFERENCE`) compressing smoothly over wet forest rock garden
- `@LOCATION_REFERENCE` (required): Misty moss-and-granite mountain bike trail drop (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Enduro rider (`@PERSON_REFERENCE`) wearing full-face helmet dropping cleanly off jagged granite shelf)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty moss-and-granite mountain bike trail drop (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Gold-anodized upside-down mountain bike front fork (`@PRODUCT_REFERENCE`) compressing smoothly over wet forest rock garden)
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
0–4s: Tight 85mm view of mossy granite trail drop landing (`@LOCATION_REFERENCE`).

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, front tire lands smoothly as gold `@PRODUCT_REFERENCE` stanchions compress plushly and rebound clean.

## Main Production Prompt

### A. Video Objective
Showcase plush suspension engineering and rough-terrain control.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Enduro rider (`@PERSON_REFERENCE`) wearing full-face helmet dropping cleanly off jagged granite shelf. Gold-anodized upside-down mountain bike front fork (`@PRODUCT_REFERENCE`) compressing smoothly over wet forest rock garden.

### D. Environment, Physical Geography & Prop Continuity
Misty moss-and-granite mountain bike trail drop (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm prime locked low beside rock landing zone tracking fork compression, 24fps.

### F. Lighting
Soft 5000K misty woodland light glinting off gold-anodized stanchions.

### G. Motion, Physics & Action Timing
0–4s: Tight 85mm view of mossy granite trail drop landing (`@LOCATION_REFERENCE`). 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, front tire lands smoothly as gold `@PRODUCT_REFERENCE` stanchions compress plushly and rebound clean.

### H. Audio
Crisp plush hydraulic air-fork hiss, tire-on-moss thud, and subtle chain clatter. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid violent over-the-bars crash, wobbly bent wheel, extra spokes, or distorted helmet.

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

- Inspired by 2026 MTB enduro rock-drop suspension compression Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

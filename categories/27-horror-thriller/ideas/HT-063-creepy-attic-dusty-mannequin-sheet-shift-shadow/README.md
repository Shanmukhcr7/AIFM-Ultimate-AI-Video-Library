# HT-063: Tailor's Dark Attic Dressmaker Mannequin Shadow

Category: Horror and Thriller
Subcategory: Uncanny Psychological Horror
Concept ID: HT-063
Duration: 8 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Horror & thriller fans
Recommended Platform: TikTok, Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Execute classic mannequin paranoia cleanly in 8 seconds.

## Visual Hook

Sweeping a flashlight past three headless linen mannequins — snapping back when a fourth shadow wasn't there before.

## Creative Objective

Teach tight flashlight pan sweep back onto subtle shifted posture.

## Why This Concept Works

Dressmaker mannequins in dark basements trigger instant uncanny valley fear.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A cautious young woman holding flashlight scanning cluttered dark tailor's basement.
- `@PRODUCT_REFERENCE` (required): Row of headless linen dressmaker mannequins casting tall eerie shadows.
- `@LOCATION_REFERENCE` (required): Cluttered dark basement tailor archive.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A cautious young woman holding flashlight scanning cluttered dark tailor's basement.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Cluttered dark basement tailor archive.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Row of headless linen dressmaker mannequins casting tall eerie shadows.)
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
Flashlight beam sweeps slowly left across three motionless canvas dressmaker forms.

Scene 2 (4–8s):
Duration: 4 seconds.
Beam snaps back right onto fourth mannequin standing noticeably turned facing directly toward camera.

## Main Production Prompt

### A. Video Objective
Teach tight flashlight pan sweep back onto subtle shifted posture.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A cautious young woman holding flashlight scanning cluttered dark tailor's basement.. Row of headless linen dressmaker mannequins casting tall eerie shadows..

### D. Environment, Physical Geography & Prop Continuity
Cluttered dark basement tailor archive.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Tight 50mm handheld pan sweeping flashlight beam left across mannequins then snapping back right.

### F. Lighting
Pitch-black cellar cut sharply by single harsh handheld flashlight cone.

### G. Motion, Physics & Action Timing
Flashlight beam sweeps slowly left across three motionless canvas dressmaker forms. Beam snaps back right onto fourth mannequin standing noticeably turned facing directly toward camera.

### H. Audio
Quiet dusty room silence broken by faint scrape of wooden stand on concrete and startled gasp.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
bloody severed limbs, cartoon zombie monster, extra fingers, watermark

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

- Inspired by Inspired by indie mannequin-suspense shorts on TikTok (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# NG-033: True Anamorphic 2.39:1 Flare Walk

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Experimental Optics & Color
Concept ID: NG-033
Duration: 20 seconds
Difficulty: Beginner
Format: Personalised (@PERSON_REFERENCE)
Target Audience: Cinematographers, indie directors, and film students
Recommended Platform: Vimeo / YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Teach AIFM students genuine optical anamorphic characteristics beyond black letterbox bars.

## Visual Hook

Every distant raindrop streetlight stretches into tall vertical ovals and crisp horizontal flares.

## Creative Objective

Elevate AI narrative shorts with authentic cinematic lens distortion physics.

## Why This Concept Works

Oval bokeh and edge barrel breathing immediately trigger theatrical cinema cues.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Protagonist walking calmly down rain-slicked neon market street under clear umbrella
- `@PRODUCT_REFERENCE` (required): Authentic 2x anamorphic lens physics: vertical oval bokeh and horizontal cyan streak flares
- `@LOCATION_REFERENCE` (required): Bustling rainy night alley glowing with warm ramen lanterns and wet asphalt
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Protagonist walking calmly down rain-slicked neon market street under clear umbrella)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bustling rainy night alley glowing with warm ramen lanterns and wet asphalt)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Authentic 2x anamorphic lens physics: vertical oval bokeh and horizontal cyan streak flares)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–10s, Scene 2: 10–20s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–10s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (10–20s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–10s):
Duration: 10 seconds.
Subject walks steadily forward as tall vertical oval bokeh lights drift softly behind.

Scene 2 (10–20s):
Duration: 10 seconds.
Passing scooter headlight triggers a clean horizontal cyan anamorphic streak flare.

## Main Production Prompt

### A. Video Objective
Elevate AI narrative shorts with authentic cinematic lens distortion physics.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Protagonist walking calmly down rain-slicked neon market street under clear umbrella. Authentic 2x anamorphic lens physics: vertical oval bokeh and horizontal cyan streak flares.

### D. Environment, Physical Geography & Prop Continuity
Bustling rainy night alley glowing with warm ramen lanterns and wet asphalt. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Steadicam 40mm 2x anamorphic tracking shot gliding backward through wet night alley

### F. Lighting
Wet asphalt reflecting amber lantern light with crisp horizontal blue lens streaks

### G. Motion, Physics & Action Timing
Subject walks steadily forward as tall vertical oval bokeh lights drift softly behind. Passing scooter headlight triggers a clean horizontal cyan anamorphic streak flare.

### H. Audio
Steady rain on umbrella, soft wet footsteps, distant muted city night hum.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
circular spherical bokeh, fake digital lens flare sticker, warped face

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 10s / 10s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by True optical anamorphic prompting guides shared on AI cinematography blogs, 2026-06. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

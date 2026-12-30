# SP-065: The 4x100m Relay Full-Speed Blind Baton Exchange

Category: Sports Commercials
Subcategory: Track & Olympic Athletics
Concept ID: SP-065
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Track athletes and team-sport brands aged 14–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit stadium exchange zone (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` teammates execute a flawless full-speed blind hand-off of an anodized gold baton (`@PRODUCT_REFERENCE`).

## Visual Hook

At twenty-two miles an hour without looking back, anodized gold aluminum snaps cleanly into an outstretched blind palm.

## Creative Objective

Showcase split-second trust, speed, and team synchronization.

## Why This Concept Works

Flawless blind relay exchanges embody peak athletic teamwork.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Two sprinters (`@PERSON_REFERENCE`) in matching sleek dark racing singlets sprinting full speed through exchange zone
- `@PRODUCT_REFERENCE` (required): Anodized gold aluminum track relay baton (`@PRODUCT_REFERENCE`) slapped cleanly into outstretched blind rear palm
- `@LOCATION_REFERENCE` (required): Sunlit outdoor stadium 400m terracotta track exchange zone (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Two sprinters (`@PERSON_REFERENCE`) in matching sleek dark racing singlets sprinting full speed through exchange zone)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit outdoor stadium 400m terracotta track exchange zone (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Anodized gold aluminum track relay baton (`@PRODUCT_REFERENCE`) slapped cleanly into outstretched blind rear palm)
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
0–4s: Smooth 50mm tracking shot as outgoing sprinter accelerates smoothly holding steady blind rear palm.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, incoming sprinter snaps `@PRODUCT_REFERENCE` cleanly down into palm without breaking stride.

## Main Production Prompt

### A. Video Objective
Showcase split-second trust, speed, and team synchronization.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Two sprinters (`@PERSON_REFERENCE`) in matching sleek dark racing singlets sprinting full speed through exchange zone. Anodized gold aluminum track relay baton (`@PRODUCT_REFERENCE`) slapped cleanly into outstretched blind rear palm.

### D. Environment, Physical Geography & Prop Continuity
Sunlit outdoor stadium 400m terracotta track exchange zone (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm prime tracking smoothly parallel through full-speed exchange zone, 24fps.

### F. Lighting
Warm 4500K afternoon stadium sunlight glinting off anodized gold baton.

### G. Motion, Physics & Action Timing
0–4s: Smooth 50mm tracking shot as outgoing sprinter accelerates smoothly holding steady blind rear palm. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, incoming sprinter snaps `@PRODUCT_REFERENCE` cleanly down into palm without breaking stride.

### H. Audio
Crisp overlapping track-spike cadence and sharp aluminum-into-palm slap. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid dropped bouncing baton on track, colliding runners, extra arms, or distorted hands.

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

- Inspired by 2026 track 4x100m relay blind baton pass Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

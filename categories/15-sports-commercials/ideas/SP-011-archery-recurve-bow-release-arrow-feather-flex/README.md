# SP-011: The Olympic Recurve Bow Clicker Release & Arrow Flight

Category: Sports Commercials
Subcategory: Precision & Target Sports
Concept ID: SP-011
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Archers, Olympic sport fans, and focus brands aged 18–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a calm sunlit archery range (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` holds rock-steady full draw on an Olympic recurve bow (`@PRODUCT_REFERENCE`) and releases cleanly on the clicker.

## Visual Hook

At full anchor beneath the chin, one tiny metal clicker snaps—launching a carbon arrow cleanly downrange in breathless silence.

## Creative Objective

Capture meditative focus, stillness, and sudden explosive release.

## Why This Concept Works

Extreme stillness followed by crisp bowstring release holds intense tension.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Archer (`@PERSON_REFERENCE`) wearing sleek chest guard and finger tab holding motionless anchor at chin
- `@PRODUCT_REFERENCE` (required): Precision machined matte-silver Olympic recurve bow (`@PRODUCT_REFERENCE`) drawn taut with carbon arrow and bright vanes
- `@LOCATION_REFERENCE` (required): Quiet sunlit outdoor archery range lawn (`@LOCATION_REFERENCE`) in calm afternoon breeze
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Archer (`@PERSON_REFERENCE`) wearing sleek chest guard and finger tab holding motionless anchor at chin)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet sunlit outdoor archery range lawn (`@LOCATION_REFERENCE`) in calm afternoon breeze)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Precision machined matte-silver Olympic recurve bow (`@PRODUCT_REFERENCE`) drawn taut with carbon arrow and bright vanes)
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
0–4s: Tight 85mm close-up of `@PERSON_REFERENCE` holding motionless full draw on `@PRODUCT_REFERENCE`.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, fingers relax cleanly off string, snapping carbon arrow cleanly forward.

## Main Production Prompt

### A. Video Objective
Capture meditative focus, stillness, and sudden explosive release.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Archer (`@PERSON_REFERENCE`) wearing sleek chest guard and finger tab holding motionless anchor at chin. Precision machined matte-silver Olympic recurve bow (`@PRODUCT_REFERENCE`) drawn taut with carbon arrow and bright vanes.

### D. Environment, Physical Geography & Prop Continuity
Quiet sunlit outdoor archery range lawn (`@LOCATION_REFERENCE`) in calm afternoon breeze. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm shallow-DOF prime locked tightly on anchor hand, string, and riser, 24fps.

### F. Lighting
Warm 4500K afternoon side light glinting off machined silver riser and fletching.

### G. Motion, Physics & Action Timing
0–4s: Tight 85mm close-up of `@PERSON_REFERENCE` holding motionless full draw on `@PRODUCT_REFERENCE`. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, fingers relax cleanly off string, snapping carbon arrow cleanly forward.

### H. Audio
Hushed outdoor stillness broken by tiny sharp metal clicker snap and crisp bowstring twang. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid bent rubbery bow limbs, floating detached arrows, extra fingers, or distorted anatomy.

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

- Inspired by 2026 Olympic recurve archery clicker release Shorts. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

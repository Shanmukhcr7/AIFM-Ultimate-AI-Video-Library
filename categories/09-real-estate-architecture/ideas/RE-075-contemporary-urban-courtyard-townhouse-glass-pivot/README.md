# RE-075: The Urban Townhouse Garden Glass Pivot Wall Opening

Category: Real Estate and Architecture Videos
Subcategory: Architectural Entrances
Concept ID: RE-075
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: City remodelers and custom architects aged 28–58
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit city townhouse kitchen (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` swings a nine-foot blackened-steel glass pivot door (`@PRODUCT_REFERENCE`) open onto an ivy-walled bluestone garden.

## Visual Hook

A nine-foot blackened-steel glass pivot door swings effortlessly open—connecting a sleek kitchen straight to an ivy courtyard.

## Creative Objective

Show dramatic indoor-outdoor garden flow in urban townhouses.

## Why This Concept Works

Oversized steel-framed pivot doors convert tight city backyards into living extensions.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Owner's hand (`@PERSON_REFERENCE`) gently turning a tall blackened-steel glass pivot door open
- `@PRODUCT_REFERENCE` (required): Nine-foot blackened-steel-and-glass pivot garden door (`@PRODUCT_REFERENCE`) swinging open cleanly onto bluestone courtyard
- `@LOCATION_REFERENCE` (required): Sunlit restored city townhouse rear kitchen (`@LOCATION_REFERENCE`) opening to ivy-walled courtyard garden
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Owner's hand (`@PERSON_REFERENCE`) gently turning a tall blackened-steel glass pivot door open)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit restored city townhouse rear kitchen (`@LOCATION_REFERENCE`) opening to ivy-walled courtyard garden)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Nine-foot blackened-steel-and-glass pivot garden door (`@PRODUCT_REFERENCE`) swinging open cleanly onto bluestone courtyard)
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
0–4s: Smooth 24mm approach as `@PERSON_REFERENCE` nudges tall steel-and-glass pivot door (`@PRODUCT_REFERENCE`) smoothly open.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera glides outside onto bluestone patio framed by lush green ivy.

## Main Production Prompt

### A. Video Objective
Show dramatic indoor-outdoor garden flow in urban townhouses.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Owner's hand (`@PERSON_REFERENCE`) gently turning a tall blackened-steel glass pivot door open. Nine-foot blackened-steel-and-glass pivot garden door (`@PRODUCT_REFERENCE`) swinging open cleanly onto bluestone courtyard.

### D. Environment, Physical Geography & Prop Continuity
Sunlit restored city townhouse rear kitchen (`@LOCATION_REFERENCE`) opening to ivy-walled courtyard garden. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm wide gimbal gliding out through swinging glass pivot door, 24fps.

### F. Lighting
Bright 4900K afternoon garden light streaming into sleek oak kitchen.

### G. Motion, Physics & Action Timing
0–4s: Smooth 24mm approach as `@PERSON_REFERENCE` nudges tall steel-and-glass pivot door (`@PRODUCT_REFERENCE`) smoothly open. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera glides outside onto bluestone patio framed by lush green ivy.

### H. Audio
Soft heavy steel-glass pivot whisper and immediate outdoor garden birdsong. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid clunky sliding vinyl patio doors, cluttered garden hoses, crooked mullions, or distorted fingers.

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

- Inspired by 2026 townhouse steel-glass pivot garden door Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

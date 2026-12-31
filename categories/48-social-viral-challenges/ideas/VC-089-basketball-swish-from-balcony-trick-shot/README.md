# VC-089: Second-Floor Balcony Basketball Swish Trick Shot

Category: Social Media Viral Challenges
Subcategory: 10-Second Visual Hook Challenges
Concept ID: VC-089
Duration: 10 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Sports trick-shotters, weekend creators
Recommended Platform: TikTok / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Classic high-arc driveway basketball trick-shot.

## Visual Hook

Nothing-but-net from the second-floor terrace—pure driveway trick-shot satisfaction.

## Creative Objective

Deliver smooth realistic parabolic ball flight and crisp white net *SWISH*.

## Why This Concept Works

Clean nothing-but-net balcony shots always trigger huge replays.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE shooting crisp basketball arc from second-floor terrace straight into driveway hoop.
- `@PRODUCT_REFERENCE` (required): Classic orange basketball arcing cleanly through white chain/nylon driveway net.
- `@LOCATION_REFERENCE` (required): Sunlit suburban driveway beneath wooden terrace balcony.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE shooting crisp basketball arc from second-floor terrace straight into driveway hoop.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit suburban driveway beneath wooden terrace balcony.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Classic orange basketball arcing cleanly through white chain/nylon driveway net.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–5s):
Duration: 5 seconds.
@PERSON_REFERENCE releases smooth high basketball arc from sunlit second-floor terrace.

Scene 2 (5–10s):
Duration: 5 seconds.
Orange ball drops dead-center through white net with crisp *SWISH* as arms shoot up.

## Main Production Prompt

### A. Video Objective
Deliver smooth realistic parabolic ball flight and crisp white net *SWISH*.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE shooting crisp basketball arc from second-floor terrace straight into driveway hoop.. Classic orange basketball arcing cleanly through white chain/nylon driveway net..

### D. Environment, Physical Geography & Prop Continuity
Sunlit suburban driveway beneath wooden terrace balcony.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm wide driveway angle tracking ball drop from balcony straight through net.

### F. Lighting
Warm late-afternoon golden driveway sunlight.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE releases smooth high basketball arc from sunlit second-floor terrace. Orange ball drops dead-center through white net with crisp *SWISH* as arms shoot up.

### H. Audio
Crisp nylon net *SWISH!*, triumphant balcony roar and clap.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
warped bending hoop, teleporting ball, extra limbs, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 5s / 5s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by viral balcony nothing-but-net trick-shot Shorts (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

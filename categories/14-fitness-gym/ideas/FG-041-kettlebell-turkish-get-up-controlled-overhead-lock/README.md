# FG-041: The Slow-Control Kettlebell Turkish Get-Up Stability

Category: Fitness and Gym Promotions
Subcategory: Personal Training & Coaching
Concept ID: FG-041
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Functional strength movers aged 24–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On clean performance turf (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` rises slowly from half-kneeling to standing while keeping a cast-iron kettlebell (`@PRODUCT_REFERENCE`) rock-steady overhead.

## Visual Hook

Eyes locked upward onto sixteen kilos of cast iron, a slow Turkish get-up rises cleanly from kneeling lunge to tall standing.

## Creative Objective

Demonstrate full-body shoulder stability and core integration.

## Why This Concept Works

Slow controlled Turkish get-ups signal true functional coaching authority.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Coach (`@PERSON_REFERENCE`) wearing fitted black athletic wear moving smoothly from kneeling lunge to standing
- `@PRODUCT_REFERENCE` (required): Matte black 16kg cast-iron kettlebell (`@PRODUCT_REFERENCE`) balanced vertically straight overhead with locked elbow
- `@LOCATION_REFERENCE` (required): Clean sunlit functional turf studio (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Coach (`@PERSON_REFERENCE`) wearing fitted black athletic wear moving smoothly from kneeling lunge to standing)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean sunlit functional turf studio (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte black 16kg cast-iron kettlebell (`@PRODUCT_REFERENCE`) balanced vertically straight overhead with locked elbow)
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
0–5s: Smooth 35mm side-quarter shot as `@PERSON_REFERENCE` stabilizes half-kneeling lunge beneath vertical `@PRODUCT_REFERENCE`.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, athlete drives steadily through rear foot into tall poised standing lockout.

## Main Production Prompt

### A. Video Objective
Demonstrate full-body shoulder stability and core integration.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Coach (`@PERSON_REFERENCE`) wearing fitted black athletic wear moving smoothly from kneeling lunge to standing. Matte black 16kg cast-iron kettlebell (`@PRODUCT_REFERENCE`) balanced vertically straight overhead with locked elbow.

### D. Environment, Physical Geography & Prop Continuity
Clean sunlit functional turf studio (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime rising smoothly alongside athlete from knee to standing height, 24fps.

### F. Lighting
Clean 4800K studio window light sculpting locked vertical arm and posture.

### G. Motion, Physics & Action Timing
0–5s: Smooth 35mm side-quarter shot as `@PERSON_REFERENCE` stabilizes half-kneeling lunge beneath vertical `@PRODUCT_REFERENCE`. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, athlete drives steadily through rear foot into tall poised standing lockout.

### H. Audio
Calm controlled nasal exhale and quiet studio turf room tone. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid bent collapsing elbow, wobbling torso, extra limbs, or distorted hands.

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

- Inspired by 2026 functional fitness Turkish get-up Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

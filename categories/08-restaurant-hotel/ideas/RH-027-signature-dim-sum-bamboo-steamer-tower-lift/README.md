# RH-027: The Stacked Bamboo Dim Sum Steamer Lid Lift & Steam Cloud

Category: Restaurant and Hotel Promotions
Subcategory: Cafés, Brunch & All-Day Dining
Concept ID: RH-027
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Brunch diners and Asian dining fans aged 18–55
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit tea-house table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts a woven bamboo steamer lid (`@PRODUCT_REFERENCE`), unveiling steaming translucent har gow and golden siu mai.

## Visual Hook

A woven bamboo lid lifts away—releasing a fragrant white steam cloud over jewel-like translucent dim sum dumplings.

## Creative Objective

Show piping-hot tableside arrival and intricate dim sum craft.

## Why This Concept Works

Bamboo steamer lid lifts deliver reliable steam-reveal cravings.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Server's hand (`@PERSON_REFERENCE`) lifting a woven bamboo steamer lid smoothly
- `@PRODUCT_REFERENCE` (required): Woven bamboo steamer basket (`@PRODUCT_REFERENCE`) holding translucent pleated har gow shrimp dumplings and bright roe-topped siu mai
- `@LOCATION_REFERENCE` (required): Warm teak dim sum dining table (`@LOCATION_REFERENCE`) in soft morning tea-house light
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from \prompts/character-sheets/\ and \prompts/location/\n- Anchor Scene 2 with \@PREVIOUS_SCENE_LAST_FRAME\ to preserve continuity

## Production Assets Summary

- **Characters Required:** See \prompts/character-sheets/character-sheet.md\n- **Locations Required:** 1 primary location (\@LOCATION_REFERENCE\)
- **Props / Products Required:** \@PRODUCT_REFERENCE\n- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–4s):
Duration: 4 seconds.
0–4s: Tight 50mm close-up of stacked bamboo steamer (`@PRODUCT_REFERENCE`) with wisps of hot steam escaping the lid.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the woven lid cleanly, releasing full steam over glossy dumplings.

## Main Production Prompt

### A. Video Objective
Show piping-hot tableside arrival and intricate dim sum craft.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Server's hand (`@PERSON_REFERENCE`) lifting a woven bamboo steamer lid smoothly. Woven bamboo steamer basket (`@PRODUCT_REFERENCE`) holding translucent pleated har gow shrimp dumplings and bright roe-topped siu mai.

### D. Environment, Physical Geography & Prop Continuity
Warm teak dim sum dining table (`@LOCATION_REFERENCE`) in soft morning tea-house light. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm prime angled 35 degrees over basket, 24fps.

### F. Lighting
Warm 4200K morning tea-house window backlight illuminating rising steam cloud.

### G. Motion, Physics & Action Timing
0–4s: Tight 50mm close-up of stacked bamboo steamer (`@PRODUCT_REFERENCE`) with wisps of hot steam escaping the lid. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the woven lid cleanly, releasing full steam over glossy dumplings.

### H. Audio
Soft bamboo scrape and quiet bustling tea-house room tone. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid soggy burst torn wrappers, plastic plates, gray dull lighting, or distorted fingers.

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

- Inspired by 2026 dim sum bamboo steamer lid lift TikTok. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

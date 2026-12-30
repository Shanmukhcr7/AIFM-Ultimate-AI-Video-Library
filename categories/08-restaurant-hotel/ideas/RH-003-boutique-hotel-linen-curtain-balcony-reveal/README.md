# RH-003: The Breezy Linen Curtain Pull & Mediterranean Balcony Reveal

Category: Restaurant and Hotel Promotions
Subcategory: Boutique Hotels & Suites
Concept ID: RH-003
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Design-conscious travelers aged 24–55
Recommended Platform: Instagram Reels / Pinterest Video (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a whitewashed boutique suite (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` parts airy ivory linen curtains cleanly to reveal a sunlit coastal terrace (`@PRODUCT_REFERENCE`).

## Visual Hook

Fingertips part breezy ivory linen curtains—flooding a serene limestone suite with sunlit Mediterranean sea views.

## Creative Objective

Showcase suite-to-view architectural transition and serene holiday mood.

## Why This Concept Works

The curtain-part reveal remains hotel marketing's highest-performing POV hook.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Guest's hand (`@PERSON_REFERENCE`) gently drawing back airy ivory linen sheer curtains
- `@PRODUCT_REFERENCE` (required): Sunlit wrought-iron boutique suite terrace (`@PRODUCT_REFERENCE`) with two espresso cups and limestone balustrade
- `@LOCATION_REFERENCE` (required): Minimalist whitewashed Mediterranean hotel suite (`@LOCATION_REFERENCE`) opening to azure coastal rooftops
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from \prompts/character-sheets/\ and \prompts/location/\n- Anchor Scene 2 with \@PREVIOUS_SCENE_LAST_FRAME\ to preserve continuity

## Production Assets Summary

- **Characters Required:** See \prompts/character-sheets/character-sheet.md\n- **Locations Required:** 1 primary location (\@LOCATION_REFERENCE\)
- **Props / Products Required:** \@PRODUCT_REFERENCE\n- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–5s):
Duration: 5 seconds.
0–5s: Soft interior 28mm view as `@PERSON_REFERENCE` grips airy ivory linen curtains backlit by coastal sun.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, curtains glide open smoothly, revealing sunlit wrought-iron terrace (`@PRODUCT_REFERENCE`) and azure sea.

## Main Production Prompt

### A. Video Objective
Showcase suite-to-view architectural transition and serene holiday mood.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Guest's hand (`@PERSON_REFERENCE`) gently drawing back airy ivory linen sheer curtains. Sunlit wrought-iron boutique suite terrace (`@PRODUCT_REFERENCE`) with two espresso cups and limestone balustrade.

### D. Environment, Physical Geography & Prop Continuity
Minimalist whitewashed Mediterranean hotel suite (`@LOCATION_REFERENCE`) opening to azure coastal rooftops. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
28mm wide prime tracking smoothly toward open French doors, 24fps.

### F. Lighting
Bright 4800K coastal morning sun streaming through translucent linen folds.

### G. Motion, Physics & Action Timing
0–5s: Soft interior 28mm view as `@PERSON_REFERENCE` grips airy ivory linen curtains backlit by coastal sun. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, curtains glide open smoothly, revealing sunlit wrought-iron terrace (`@PRODUCT_REFERENCE`) and azure sea.

### H. Audio
Soft linen rustle, gentle wooden French door creak, and distant sea breeze. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid blown-out white window glare, stiff plastic curtains, cluttered luggage mess, or distorted fingers.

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

- Inspired by 2026 boutique hotel balcony curtain-reveal Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

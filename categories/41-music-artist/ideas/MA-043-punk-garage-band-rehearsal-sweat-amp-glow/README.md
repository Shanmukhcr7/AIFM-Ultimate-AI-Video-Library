# MA-043: Raw Garage Band Rehearsal Under Single Hanging Bulb

Category: Music and Artist Promotions
Subcategory: Tour Announcements & Live Concert Hype
Concept ID: MA-043
Duration: 15 seconds
Difficulty: Intermediate
Format: Text-to-Video
Target Audience: Indie rock/punk bands, underground gig promoters
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Raw energetic garage-rock single promo.

## Visual Hook

One swinging bulb, cranked tube amps, and a basement riff loud enough to rattle the rafters.

## Creative Objective

Capture visceral cymbal crash shimmer and dynamic swinging bulb shadows.

## Why This Concept Works

Authentic sweaty garage-band energy cuts through overly polished pop feeds.

## Required References

- `@PRODUCT_REFERENCE` (required): Battered Marshall-style amp stack, acoustic drum kit, and swinging bare Edison bulb.
- `@LOCATION_REFERENCE` (required): Cramped rug-lined suburban garage rehearsal room.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Cramped rug-lined suburban garage rehearsal room.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Battered Marshall-style amp stack, acoustic drum kit, and swinging bare Edison bulb.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–7s):
Duration: 7 seconds.
Drumsticks count four crisp clicks before crashing cleanly onto shimmering brass ride cymbal.

Scene 2 (7–15s):
Duration: 8 seconds.
Guitarist and bassist lean in head-nodding energetically beneath swinging amber bulb.

## Main Production Prompt

### A. Video Objective
Capture visceral cymbal crash shimmer and dynamic swinging bulb shadows.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Battered Marshall-style amp stack, acoustic drum kit, and swinging bare Edison bulb..

### D. Environment, Physical Geography & Prop Continuity
Cramped rug-lined suburban garage rehearsal room.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm energetic handheld whip-pan from crashing brass cymbal to shouting singer.

### F. Lighting
Dramatic single warm overhead swinging bulb casting shifting garage shadows.

### G. Motion, Physics & Action Timing
Drumsticks count four crisp clicks before crashing cleanly onto shimmering brass ride cymbal. Guitarist and bassist lean in head-nodding energetically beneath swinging amber bulb.

### H. Audio
Four crisp drumstick clicks exploding into raw crunchy garage-rock guitar riff.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
glossy sterile pop stage, frozen mannequin poses, extra limbs, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 7s / 8s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by DIY garage-rock rehearsal TikTok teasers (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

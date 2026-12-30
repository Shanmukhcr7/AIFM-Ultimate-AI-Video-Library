# AA-078: V8 Jet-Sprint Boat Razor Turn Through Shallow Reeds

Category: Action and Adventure
Subcategory: Extreme Water Racing
Concept ID: AA-078
Duration: 8 seconds
Difficulty: Intermediate
Format: Text-to-Video
Target Audience: Motorsport & extreme boat fans
Recommended Platform: TikTok, Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Showcase lightning-fast V8 jet-sprint cornering physics.

## Visual Hook

Pulling 4 Gs in an 800-horsepower jet boat snapping 90-degree corners inches from grassy banks.

## Creative Objective

Teach instantaneous flat water-slide pivot and high jet-roost spray.

## Why This Concept Works

Jet-sprint boats snapping 90-degree hairpins look impossibly fast.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Helmeted pilot and navigator bracing tightly inside tiny open-cockpit aluminum jet-sprint hull.
- `@PRODUCT_REFERENCE` (required): Compact neon-green V8 jet-sprint boat pivoting 90 degrees instantaneously in shallow channel.
- `@LOCATION_REFERENCE` (required): Twisting narrow mud-and-reed shallow dirt-track water course.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Helmeted pilot and navigator bracing tightly inside tiny open-cockpit aluminum jet-sprint hull.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Twisting narrow mud-and-reed shallow dirt-track water course.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact neon-green V8 jet-sprint boat pivoting 90 degrees instantaneously in shallow channel.)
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
Tiny aluminum V8 jet boat blasts straight down narrow green reed channel.

Scene 2 (4–8s):
Duration: 4 seconds.
Navigator points sharp right; hull snaps sideways 90 degrees throwing white jet spray and roaring onward.

## Main Production Prompt

### A. Video Objective
Teach instantaneous flat water-slide pivot and high jet-roost spray.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Helmeted pilot and navigator bracing tightly inside tiny open-cockpit aluminum jet-sprint hull.. Compact neon-green V8 jet-sprint boat pivoting 90 degrees instantaneously in shallow channel..

### D. Environment, Physical Geography & Prop Continuity
Twisting narrow mud-and-reed shallow dirt-track water course.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
High-angle 24mm bank-side whip-pan tracking screaming jet boat slicing narrow reed hairpin.

### F. Lighting
Bright afternoon sunlight sparkling on churning muddy spray.

### G. Motion, Physics & Action Timing
Tiny aluminum V8 jet boat blasts straight down narrow green reed channel. Navigator points sharp right; hull snaps sideways 90 degrees throwing white jet spray and roaring onward.

### H. Audio
Deafening high-RPM V8 marine exhaust roar + sharp pressurized water jet hiss.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
flying into grass crash, warped hull, extra limbs, watermark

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

- Inspired by Inspired by New Zealand V8 Jet-Sprint racing clips on YouTube (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

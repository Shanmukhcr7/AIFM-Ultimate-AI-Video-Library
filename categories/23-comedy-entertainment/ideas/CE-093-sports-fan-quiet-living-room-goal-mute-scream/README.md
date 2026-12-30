# CE-093: Midnight Match Fan Silent Muted Sofa Scream

Category: Comedy and Entertainment
Subcategory: Sports Fan Comedy
Concept ID: CE-093
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Football/cricket fans, parents with sleeping kids
Recommended Platform: TikTok, Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parody midnight live-sports joy when the rest of the house is asleep.

## Visual Hook

Last-minute winning goal at 1 AM — exploding into a completely silent, vibrating fist-pumping sofa scream.

## Creative Objective

Teach explosive silent vibration celebration clutching sofa cushion.

## Why This Concept Works

Indian & global sports fans watching midnight matches know the silent-pillow-scream well.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A wild-eyed sports fan leaping off sofa mid-celebration — slamming hand over his own mouth doing a silent shaking celebration.
- `@PRODUCT_REFERENCE` (required): Glowing TV screen reflection and sofa throw pillow clutched tight.
- `@LOCATION_REFERENCE` (required): Dark midnight living room beside sleeping baby/family bedroom door.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A wild-eyed sports fan leaping off sofa mid-celebration — slamming hand over his own mouth doing a silent shaking celebration.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark midnight living room beside sleeping baby/family bedroom door.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Glowing TV screen reflection and sofa throw pillow clutched tight.)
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
Fan leans forward biting knuckles tensely on sofa edge in dark living room.

Scene 2 (5–10s):
Duration: 5 seconds.
He leaps upright punching air silently, slapping both hands over mouth vibrating wildly with joy.

## Main Production Prompt

### A. Video Objective
Teach explosive silent vibration celebration clutching sofa cushion.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A wild-eyed sports fan leaping off sofa mid-celebration — slamming hand over his own mouth doing a silent shaking celebration.. Glowing TV screen reflection and sofa throw pillow clutched tight..

### D. Environment, Physical Geography & Prop Continuity
Dark midnight living room beside sleeping baby/family bedroom door.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 35mm living-room arc capturing silent leaping fist-pump into couch pillow.

### F. Lighting
Cool blue glowing television light illuminating ecstatic silent face in dark room.

### G. Motion, Physics & Action Timing
Fan leans forward biting knuckles tensely on sofa edge in dark living room. He leaps upright punching air silently, slapping both hands over mouth vibrating wildly with joy.

### H. Audio
Dead silent midnight room except muffled *mmmmm!* pillow celebration and quiet floor creak.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
waking screaming crying chaos, distorted face, extra limbs, watermark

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

- Inspired by Inspired by midnight World-Cup / Champions-League silent fan reels on Instagram (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

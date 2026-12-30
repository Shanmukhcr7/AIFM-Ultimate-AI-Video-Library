# DR-018: Coral Nursery Diver Fragment Tie

Category: Documentary and Real-World Stories
Subcategory: Conservation Stories
Concept ID: DR-018
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Marine conservationists, ocean documentary creators
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Underwater conservation documentary showing hands-on coral reef restoration.

## Visual Hook

Planting underwater trees one tiny coral fragment at a time to bring reefs back alive.

## Creative Objective

Teach crystal underwater sunbeams and calm steady gloved marine fieldwork.

## Why This Concept Works

Hopeful coral-restoration visuals stand out against bleak climate news.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Marine biologist scuba diver (@PERSON_REFERENCE) carefully tying tiny healthy coral branch onto underwater reef tree.
- `@PRODUCT_REFERENCE` (required): PVC reef nursery tree hung with vibrant growing staghorn coral fragments.
- `@LOCATION_REFERENCE` (required): Crystal-clear sunlit tropical turquoise reef nursery teeming with tiny reef fish.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Marine biologist scuba diver (@PERSON_REFERENCE) carefully tying tiny healthy coral branch onto underwater reef tree.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Crystal-clear sunlit tropical turquoise reef nursery teeming with tiny reef fish.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (PVC reef nursery tree hung with vibrant growing staghorn coral fragments.)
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
Bubbles rise past vibrant staghorn coral branches swaying gently on underwater nursery line.

Scene 2 (7–15s):
Duration: 8 seconds.
Diver secures fresh coral fragment cleanly onto frame as tiny yellow damselfish dart past.

## Main Production Prompt

### A. Video Objective
Teach crystal underwater sunbeams and calm steady gloved marine fieldwork.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Marine biologist scuba diver (@PERSON_REFERENCE) carefully tying tiny healthy coral branch onto underwater reef tree.. PVC reef nursery tree hung with vibrant growing staghorn coral fragments..

### D. Environment, Physical Geography & Prop Continuity
Crystal-clear sunlit tropical turquoise reef nursery teeming with tiny reef fish.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm calm buoyant underwater glide circling gently around coral nursery tree.

### F. Lighting
Bright shimmering turquoise tropical sunlight dancing across sandy reef bottom.

### G. Motion, Physics & Action Timing
Bubbles rise past vibrant staghorn coral branches swaying gently on underwater nursery line. Diver secures fresh coral fragment cleanly onto frame as tiny yellow damselfish dart past.

### H. Audio
Calm rhythmic scuba regulator bubbles, faint reef shrimp crackle, serene underwater stillness.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
neon plastic aquarium plants, murky mud water, deformed fish monsters, watermark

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

- Inspired by Inspired by marine coral-nursery mini-docs (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

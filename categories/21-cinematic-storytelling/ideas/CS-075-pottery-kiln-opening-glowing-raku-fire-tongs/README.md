# CS-075: Midnight Raku Kiln Opening Red-Hot Ceramic Pull

Category: Cinematic Storytelling
Subcategory: Elemental Art Drama
Concept ID: CS-075
Duration: 10 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Craft, ceramics & cinema viewers
Recommended Platform: Instagram Reels, TikTok, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Showcase raw fire-forged ceramic drama in 10 intense seconds.

## Visual Hook

Iron kiln lid lifting to reveal a blindingly incandescent orange ceramic vase glowing like molten magma.

## Creative Objective

Teach intense incandescent glow falloff onto gloved arms and night smoke.

## Why This Concept Works

Pulling glowing red-hot pottery from a dark kiln looks primal and breathtaking.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Ceramist in heavy leather gloves gripping long iron tongs to extract a white-hot glowing vase.
- `@PRODUCT_REFERENCE` (required): Incandescent glowing orange-red ceramic vessel steaming softly into cool night air.
- `@LOCATION_REFERENCE` (required): Dark outdoor backyard brick raku kiln under crisp night sky.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Ceramist in heavy leather gloves gripping long iron tongs to extract a white-hot glowing vase.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark outdoor backyard brick raku kiln under crisp night sky.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Incandescent glowing orange-red ceramic vessel steaming softly into cool night air.)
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
Heavy brick kiln lid swings open; fierce orange heat-shimmer rises into dark night.

Scene 2 (5–10s):
Duration: 5 seconds.
Long iron tongs lift a glowing incandescent ceramic vase cleanly into cool dark air.

## Main Production Prompt

### A. Video Objective
Teach intense incandescent glow falloff onto gloved arms and night smoke.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Ceramist in heavy leather gloves gripping long iron tongs to extract a white-hot glowing vase.. Incandescent glowing orange-red ceramic vessel steaming softly into cool night air..

### D. Environment, Physical Geography & Prop Continuity
Dark outdoor backyard brick raku kiln under crisp night sky.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Tight 65mm push-in at kiln rim as iron tongs lift the glowing vessel clear.

### F. Lighting
Intense fiery orange radiant glow from red-hot ceramic against pitch-dark backyard night.

### G. Motion, Physics & Action Timing
Heavy brick kiln lid swings open; fierce orange heat-shimmer rises into dark night. Long iron tongs lift a glowing incandescent ceramic vase cleanly into cool dark air.

### H. Audio
Deep roaring kiln hiss fading into crisp night air crackle as glowing glaze cools.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
exploding shattered clay bombs, distorted tongs, extra fingers, watermark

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

- Inspired by Inspired by viral Raku ceramic firing reels on TikTok & Instagram (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

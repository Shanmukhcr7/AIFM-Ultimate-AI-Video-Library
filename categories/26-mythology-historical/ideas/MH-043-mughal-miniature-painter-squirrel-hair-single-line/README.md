# MH-043: Rajasthani Court Miniature Painter Single-Hair Brush

Category: Mythology and Historical Cinematics
Subcategory: Indian Royal Art Heritage
Concept ID: MH-043
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Indian art, history & craft enthusiasts
Recommended Platform: Instagram Reels, TikTok, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Showcase breathtaking Indian miniature-painting precision.

## Visual Hook

Holding breath completely still to paint a millimeter-fine eyelash using a single-hair brush and seashell gold.

## Creative Objective

Teach extreme macro detail of fine brush nib and tiny shell pigment bowls.

## Why This Concept Works

Microscopic single-hair miniature brushwork amazes modern viewers.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A deeply focused royal court painter holding breath guiding a microscopic single-hair brush across burnished paper.
- `@PRODUCT_REFERENCE` (required): Ornate gold-and-emerald royal miniature painting beside tiny sea-shell pigment dishes.
- `@LOCATION_REFERENCE` (required): Sunlit marble palace alcove overlooking tranquil Pichola-style lake.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A deeply focused royal court painter holding breath guiding a microscopic single-hair brush across burnished paper.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit marble palace alcove overlooking tranquil Pichola-style lake.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ornate gold-and-emerald royal miniature painting beside tiny sea-shell pigment dishes.)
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
Artisan dips microscopic brush tip delicately into gleaming gold paste held in tiny white seashell.

Scene 2 (5–10s):
Duration: 5 seconds.
Steady fingertips lay down hairline gold border smoothly beside jewel-toned royal miniature.

## Main Production Prompt

### A. Video Objective
Teach extreme macro detail of fine brush nib and tiny shell pigment bowls.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A deeply focused royal court painter holding breath guiding a microscopic single-hair brush across burnished paper.. Ornate gold-and-emerald royal miniature painting beside tiny sea-shell pigment dishes..

### D. Environment, Physical Geography & Prop Continuity
Sunlit marble palace alcove overlooking tranquil Pichola-style lake.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Extreme 100mm macro push-in onto tiny delicate brush tip touching gold-edged paper.

### F. Lighting
Warm crisp morning sunlight bouncing softly off white marble alcove.

### G. Motion, Physics & Action Timing
Artisan dips microscopic brush tip delicately into gleaming gold paste held in tiny white seashell. Steady fingertips lay down hairline gold border smoothly beside jewel-toned royal miniature.

### H. Audio
Deep quiet held breath, faint brush-on-paper whisper, distant soft lake water.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
sloppy giant thick marker lines, extra fingers, blurred paper, watermark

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

- Inspired by Inspired by Udaipur miniature painting heritage reels on Instagram (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

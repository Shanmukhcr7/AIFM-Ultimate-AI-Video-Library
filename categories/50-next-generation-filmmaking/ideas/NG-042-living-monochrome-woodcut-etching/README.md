# NG-042: 16th-Century Living Woodcut Print

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Stylized Neural Rendering
Concept ID: NG-042
Duration: 20 seconds
Difficulty: Intermediate
Format: Text-to-Video / Image-to-Video
Target Audience: Documentary filmmakers, illustrators, and historians
Recommended Platform: YouTube / Vimeo / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Animate historical bookplate engravings while keeping every crosshatch stroke intact.

## Visual Hook

Carved black-ink crosshatching lines ripple alive as a woodcut ship crests stormy parchment waves.

## Creative Objective

Create unforgettable documentary sequences, podcast intros, and literary trailers.

## Why This Concept Works

Animated woodcut crosshatching gives historical narration immense visual gravitas.

## Required References

- `@PRODUCT_REFERENCE` (required): Authentic engraved copperplate crosshatching and textured rag-paper grain
- `@LOCATION_REFERENCE` (required): Living antique parchment print where black engraved lines swell into stormy ocean
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Living antique parchment print where black engraved lines swell into stormy ocean)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Authentic engraved copperplate crosshatching and textured rag-paper grain)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–10s, Scene 2: 10–20s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–10s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (10–20s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–10s):
Duration: 10 seconds.
Static engraved black-ink seascape print on textured cream cotton rag paper.

Scene 2 (10–20s):
Duration: 10 seconds.
Crosshatched waves heave smoothly while inked sails billow cleanly across parchment.

## Main Production Prompt

### A. Video Objective
Create unforgettable documentary sequences, podcast intros, and literary trailers.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Authentic engraved copperplate crosshatching and textured rag-paper grain.

### D. Environment, Physical Geography & Prop Continuity
Living antique parchment print where black engraved lines swell into stormy ocean. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 35mm crane tilt sweeping across living engraved parchment horizon

### F. Lighting
Warm museum display light skimming textured cream rag-paper fibers

### G. Motion, Physics & Action Timing
Static engraved black-ink seascape print on textured cream cotton rag paper. Crosshatched waves heave smoothly while inked sails billow cleanly across parchment.

### H. Audio
Crisp dry woodblock carving scrape, roaring vintage ocean swell, creaking wood.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
glossy modern 3D shading, blurry gray smudge, flickering ink noise

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 10s / 10s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Living copperplate engraving documentaries observed on YouTube, 2026-03. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

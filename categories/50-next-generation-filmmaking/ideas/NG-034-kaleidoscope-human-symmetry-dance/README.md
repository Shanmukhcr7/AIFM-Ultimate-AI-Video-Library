# NG-034: Architectural Mirror Kaleidoscope

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Non-Euclidean & Spatial Experiments
Concept ID: NG-034
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Music video directors and experimental visual artists
Recommended Platform: Instagram Reels / TikTok / Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Achieve Busby-Berkeley-meets-sci-fi mirror symmetry through grounded set geometry.

## Visual Hook

One single dancer's arm sweep multiplies into crisp six-fold living architectural symmetry.

## Creative Objective

Produce standout music videos and avant-garde fashion films.

## Why This Concept Works

Physically grounded mirror chambers look razor-sharp instead of chaotic AI kaleidoscopes.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Dancer in sculptural white pleated gown centered inside a 6-sided mirror chamber
- `@PRODUCT_REFERENCE` (required): True optical six-way mirror reflection geometry without messy collage cuts
- `@LOCATION_REFERENCE` (required): Hexagonal studio chamber lined floor-to-ceiling with seamless optical mirrors
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Dancer in sculptural white pleated gown centered inside a 6-sided mirror chamber)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Hexagonal studio chamber lined floor-to-ceiling with seamless optical mirrors)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (True optical six-way mirror reflection geometry without messy collage cuts)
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
Dancer steps to center of dark reflective hexagonal floor wearing sculptural pleats.

Scene 2 (7–15s):
Duration: 8 seconds.
As arms sweep outward, six crisp mirror panels echo endless synchronized geometric petals.

## Main Production Prompt

### A. Video Objective
Produce standout music videos and avant-garde fashion films.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Dancer in sculptural white pleated gown centered inside a 6-sided mirror chamber. True optical six-way mirror reflection geometry without messy collage cuts.

### D. Environment, Physical Geography & Prop Continuity
Hexagonal studio chamber lined floor-to-ceiling with seamless optical mirrors. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Overhead 24mm downward crane slowly rotating clockwise above hexagonal chamber

### F. Lighting
Crisp white top-down skylight carving dramatic pleated fabric shadows

### G. Motion, Physics & Action Timing
Dancer steps to center of dark reflective hexagonal floor wearing sculptural pleats. As arms sweep outward, six crisp mirror panels echo endless synchronized geometric petals.

### H. Audio
Clean rhythmic string pluck, subtle glass chamber resonance, soft fabric sweep.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
random asymmetrical reflections, extra mutated limbs, blurry mirror seams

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

- Inspired by Optical mirror-chamber music video direction observed on Vimeo, 2026-04. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

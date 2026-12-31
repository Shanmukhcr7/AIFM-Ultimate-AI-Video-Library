# NG-010: Impasto Oil-Paint Motion Study

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Stylized Neural Rendering
Concept ID: NG-010
Duration: 15 seconds
Difficulty: Intermediate
Format: Video-to-Video / Image-to-Video
Target Audience: Animators, music video directors, and fine artists
Recommended Platform: Instagram Reels / Vimeo / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Combine real contemporary choreography with living thick-impasto texture coherence.

## Visual Hook

Thick palette-knife oil brushstrokes leap off canvas, sweeping cobalt and gold trails mid-spin.

## Creative Objective

Produce standout music videos, gallery promos, and art-house brand films.

## Why This Concept Works

Thick tactile paint ridges feel handcrafted rather than flat digital filter noise.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Contemporary dancer performing sweeping floorwork rendered in thick impasto oil strokes
- `@PRODUCT_REFERENCE` (required): Tactile palette-knife oil painting aesthetic with real dimensional paint ridges
- `@LOCATION_REFERENCE` (required): Raw canvas studio where every dancer step smears cobalt and ochre oil across space
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Contemporary dancer performing sweeping floorwork rendered in thick impasto oil strokes)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Raw canvas studio where every dancer step smears cobalt and ochre oil across space)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tactile palette-knife oil painting aesthetic with real dimensional paint ridges)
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
Dancer rises smoothly from raw canvas floor as textured cobalt strokes trail behind.

Scene 2 (7–15s):
Duration: 8 seconds.
Full-arm spiral scatters luminous ochre paint flecks suspended across dark studio air.

## Main Production Prompt

### A. Video Objective
Produce standout music videos, gallery promos, and art-house brand films.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Contemporary dancer performing sweeping floorwork rendered in thick impasto oil strokes. Tactile palette-knife oil painting aesthetic with real dimensional paint ridges.

### D. Environment, Physical Geography & Prop Continuity
Raw canvas studio where every dancer step smears cobalt and ochre oil across space. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Dynamic 35mm low tracking orbit circling dancer's sweeping paint-like arcs

### F. Lighting
Raking gallery spotlight casting tiny physical shadows beneath thick oil ridges

### G. Motion, Physics & Action Timing
Dancer rises smoothly from raw canvas floor as textured cobalt strokes trail behind. Full-arm spiral scatters luminous ochre paint flecks suspended across dark studio air.

### H. Audio
Crisp palette knife scrape, rhythmic bare foot slide, resonant cello swell.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
jittery frame-by-frame flicker, deformed dancer limbs, flat blurry smudge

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

- Inspired by Temporal-consistent impasto AI rotoscoping observed on Vimeo, 2026-04. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

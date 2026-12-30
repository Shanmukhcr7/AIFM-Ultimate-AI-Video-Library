# CS-002: Midnight Projectionist Last Reel Beam of Dust

Category: Cinematic Storytelling
Subcategory: Character Drama
Concept ID: CS-002
Duration: 20 seconds
Difficulty: Intermediate
Format: Image-to-Video + Reference-to-Video
Target Audience: Indie film lovers, cinema students, YouTube narrative viewers
Recommended Platform: YouTube, Vimeo, Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Tell a poignant 20-second story of an aging projectionist saying goodbye to his neighborhood theater.

## Visual Hook

Golden projector beam piercing floating dust motes above empty velvet seats as the final reel winds down.

## Creative Objective

Showcase atmospheric lighting and restrained silent character acting.

## Why This Concept Works

Golden dust-beam nostalgia evokes deep emotional warmth without a single line of dialogue.

## Required References

- `@PERSON_REFERENCE` (optional/talent): An elderly 68-year-old cinema projectionist in a worn tweed vest squinting gently through a brass booth window.
- `@PRODUCT_REFERENCE` (required): Vintage 35mm brass-and-steel film projector spinning steadily with warm carbon-arc glow.
- `@LOCATION_REFERENCE` (required): Dim dusty heritage cinema projection booth overlooking empty velvet auditorium seats below.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — An elderly 68-year-old cinema projectionist in a worn tweed vest squinting gently through a brass booth window.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dim dusty heritage cinema projection booth overlooking empty velvet auditorium seats below.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Vintage 35mm brass-and-steel film projector spinning steadily with warm carbon-arc glow.)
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
35mm celluloid reel spins steadily while golden light flickers across the projectionist's spectacles.

Scene 2 (10–20s):
Duration: 10 seconds.
Final film tail slaps softly; projectionist switches off arc lamp with a quiet lingering gaze over empty velvet seats.

## Main Production Prompt

### A. Video Objective
Showcase atmospheric lighting and restrained silent character acting.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
An elderly 68-year-old cinema projectionist in a worn tweed vest squinting gently through a brass booth window.. Vintage 35mm brass-and-steel film projector spinning steadily with warm carbon-arc glow..

### D. Environment, Physical Geography & Prop Continuity
Dim dusty heritage cinema projection booth overlooking empty velvet auditorium seats below.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 50mm dolly arc from spinning 35mm reel sprocket around to the projectionist's wistful eyes.

### F. Lighting
Warm 2700K projector flicker illuminating one side of weathered face against cool dark booth.

### G. Motion, Physics & Action Timing
35mm celluloid reel spins steadily while golden light flickers across the projectionist's spectacles. Final film tail slaps softly; projectionist switches off arc lamp with a quiet lingering gaze over empty velvet seats.

### H. Audio
Rhythmic mechanical 35mm projector clatter, soft film tail flap, echoing switch click into silence.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
modern digital LCD screens, distorted film reels, extra fingers, watermark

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

- Inspired by Inspired by classic cinema-tribute shorts on Vimeo Staff Picks (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

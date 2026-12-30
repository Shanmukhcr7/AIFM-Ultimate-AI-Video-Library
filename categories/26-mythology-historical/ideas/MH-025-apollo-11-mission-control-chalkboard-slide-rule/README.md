# MH-025: 1969 Apollo Engineers Slide-Rule Trajectory Check

Category: Mythology and Historical Cinematics
Subcategory: 20th-Century Space History
Concept ID: MH-025
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Space history & Hidden-Figures fans
Recommended Platform: YouTube, Instagram Reels, LinkedIn
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Honor 1960s analog aerospace pioneers with authentic period texture.

## Visual Hook

Sliding wooden ivory slide-rules by hand to calculate a moon landing — zero laptops, pure human brilliance.

## Creative Objective

Teach crisp slide-rule cursor slide and intense chalk-dusted collaborative focus.

## Why This Concept Works

Remembering astronauts flew to the Moon using wooden slide rules inspires immense awe.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Two sharp 1960s NASA engineers in white short-sleeve shirts and narrow black ties leaning intently over wooden slide rules and chalkboards.
- `@PRODUCT_REFERENCE` (required): Classic ivory-and-mahogany bamboo slide rule and chalk orbital arcs on green slate.
- `@LOCATION_REFERENCE` (required): Warm smoky 1960s aerospace calculation room with rotary phones and ash trays.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Two sharp 1960s NASA engineers in white short-sleeve shirts and narrow black ties leaning intently over wooden slide rules and chalkboards.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm smoky 1960s aerospace calculation room with rotary phones and ash trays.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Classic ivory-and-mahogany bamboo slide rule and chalk orbital arcs on green slate.)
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
Engineer slides clear glass cursor smoothly across ivory slide rule checking orbital math.

Scene 2 (7–15s):
Duration: 8 seconds.
Colleague circles chalk trajectory arc firmly on green slate board; both nod sharply grabbing rotary phone.

## Main Production Prompt

### A. Video Objective
Teach crisp slide-rule cursor slide and intense chalk-dusted collaborative focus.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Two sharp 1960s NASA engineers in white short-sleeve shirts and narrow black ties leaning intently over wooden slide rules and chalkboards.. Classic ivory-and-mahogany bamboo slide rule and chalk orbital arcs on green slate..

### D. Environment, Physical Geography & Prop Continuity
Warm smoky 1960s aerospace calculation room with rotary phones and ash trays.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 50mm push-in from sliding wooden slide rule up to nodding 1960s engineers beside chalkboard.

### F. Lighting
Warm vintage overhead fluorescent and tungsten desk lamps casting soft 1960s film grain tone.

### G. Motion, Physics & Action Timing
Engineer slides clear glass cursor smoothly across ivory slide rule checking orbital math. Colleague circles chalk trajectory arc firmly on green slate board; both nod sharply grabbing rotary phone.

### H. Audio
Crisp chalk tap on slate, vintage rotary phone dial whir, quiet 1960s room hum.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
modern iPhone or LCD monitor, garbled giant math gibberish, extra fingers, watermark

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

- Inspired by Inspired by Apollo 11 / Hidden Figures historical period studies (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# CB-001: Executive Glass Boardroom Morning Strategy Walk

Category: Corporate and Business Promotions
Subcategory: Executive Leadership
Concept ID: CB-001
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video + Reference-to-Video
Target Audience: B2B clients, investors, enterprise partners
Recommended Platform: LinkedIn, YouTube, Corporate Website
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Open on a quiet high-rise boardroom bathed in amber dawn light as the executive walks past floor-to-ceiling windows and activates a clean data wall.

## Visual Hook

Silhouette of the executive stepping into golden sunrise shafts across the empty glass boardroom.

## Creative Objective

Establish executive authority, strategic foresight, and modern corporate composure.

## Why This Concept Works

Calm morning light paired with deliberate architectural movement signals trustworthiness without loud sales language.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A sharp 42-year-old Chief Strategy Officer wearing a tailored charcoal wool blazer over a crisp open-collar white shirt, holding a slim titanium tablet.
- `@PRODUCT_REFERENCE` (required): An interactive wall-mounted glass data display showing clean quarterly growth curves and global hub nodes.
- `@LOCATION_REFERENCE` (required): 40th-floor corner glass boardroom overlooking a misty metropolitan skyline at dawn, long walnut conference table, brushed brass chairs.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A sharp 42-year-old Chief Strategy Officer wearing a tailored charcoal wool blazer over a crisp open-collar white shirt, holding a slim titanium tablet.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — 40th-floor corner glass boardroom overlooking a misty metropolitan skyline at dawn, long walnut conference table, brushed brass chairs.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (An interactive wall-mounted glass data display showing clean quarterly growth curves and global hub nodes.)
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
Executive enters frame from left, footsteps measured along the walnut table, city skyline softly blurred behind glass.

Scene 2 (7–15s):
Duration: 8 seconds.
Executive taps the glass display; clean geometric network lines illuminate smoothly as camera arcs to a three-quarter hero portrait.

## Main Production Prompt

### A. Video Objective
Establish executive authority, strategic foresight, and modern corporate composure.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A sharp 42-year-old Chief Strategy Officer wearing a tailored charcoal wool blazer over a crisp open-collar white shirt, holding a slim titanium tablet.. An interactive wall-mounted glass data display showing clean quarterly growth curves and global hub nodes..

### D. Environment, Physical Geography & Prop Continuity
40th-floor corner glass boardroom overlooking a misty metropolitan skyline at dawn, long walnut conference table, brushed brass chairs.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Steadicam lateral tracking shot at waist-to-eye level, 35mm anamorphic lens, shallow depth of field.

### F. Lighting
Low-angle warm dawn key light through glass curtain walls, cool slate ambient fill, crisp rim light on shoulders.

### G. Motion, Physics & Action Timing
Executive enters frame from left, footsteps measured along the walnut table, city skyline softly blurred behind glass. Executive taps the glass display; clean geometric network lines illuminate smoothly as camera arcs to a three-quarter hero portrait.

### H. Audio
Soft leather footsteps on low-pile carpet, subtle digital chime when display wakes, distant muffled city hum.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
warped fingers, unreadable distorted text overlays, flickering glass reflections, unnatural stiff posture, watermark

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

- Inspired by Inspired by Fortune 500 LinkedIn leadership anthems observed on corporate Vimeo showcases (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

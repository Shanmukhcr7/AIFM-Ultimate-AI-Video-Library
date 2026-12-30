# CB-004: Engineering Consultancy Blueprint to Bridge Match Cut

Category: Corporate and Business Promotions
Subcategory: Engineering & Infrastructure
Concept ID: CB-004
Duration: 20 seconds
Difficulty: Advanced
Format: Image-to-Video + First-Last-Frame
Target Audience: Municipal planners, infrastructure investors
Recommended Platform: LinkedIn, YouTube, Investor Deck
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Connect studio design rigor directly to monumental real-world execution through one clean geometric match cut.

## Visual Hook

Pencil trace along a clean white bridge cable on paper seamlessly morphing into a towering steel stay cable in sunlight.

## Creative Objective

Showcase end-to-end civil engineering capability from concept to completion.

## Why This Concept Works

Visual match cuts communicate transformation and execution precision in under 5 seconds.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A 38-year-old senior structural engineer in a crisp linen shirt and safety vest on site, holding rolled technical drawings.
- `@PRODUCT_REFERENCE` (required): Precision architectural scale model / CAD elevation sheet transitioning into a real cable-stayed steel bridge.
- `@LOCATION_REFERENCE` (required): Minimalist sunlit studio drafting table transitioning via match cut to a sweeping coastal cable-stayed bridge at golden hour.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A 38-year-old senior structural engineer in a crisp linen shirt and safety vest on site, holding rolled technical drawings.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist sunlit studio drafting table transitioning via match cut to a sweeping coastal cable-stayed bridge at golden hour.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Precision architectural scale model / CAD elevation sheet transitioning into a real cable-stayed steel bridge.)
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
Macro glide across crisp white structural blueprint lines as the engineer places a brass scale ruler beside the cable span.

Scene 2 (10–20s):
Duration: 10 seconds.
Seamless geometric transition into a wide sunlit coastal bridge as the engineer looks up from the pedestrian deck.

## Main Production Prompt

### A. Video Objective
Showcase end-to-end civil engineering capability from concept to completion.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A 38-year-old senior structural engineer in a crisp linen shirt and safety vest on site, holding rolled technical drawings.. Precision architectural scale model / CAD elevation sheet transitioning into a real cable-stayed steel bridge..

### D. Environment, Physical Geography & Prop Continuity
Minimalist sunlit studio drafting table transitioning via match cut to a sweeping coastal cable-stayed bridge at golden hour.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Overhead macro glide over drafting paper matching seamlessly into a sweeping aerial drone ascent, 35mm lens.

### F. Lighting
Bright diffused studio daylight in Scene 1; rich golden-hour coastal sun with warm steel highlights in Scene 2.

### G. Motion, Physics & Action Timing
Macro glide across crisp white structural blueprint lines as the engineer places a brass scale ruler beside the cable span. Seamless geometric transition into a wide sunlit coastal bridge as the engineer looks up from the pedestrian deck.

### H. Audio
Crisp pencil-on-vellum scratch transitioning into coastal breeze and distant steel resonance.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
warped bridge cables, bent horizon, melting ruler, inconsistent engineer face, flickering clouds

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

- Inspired by Inspired by global AEC agency reels on Vimeo Staff Picks (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

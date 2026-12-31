# NG-014: 12fps Claymation Cybernetic Lab

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Hybrid Tactile Animation
Concept ID: NG-014
Duration: 15 seconds
Difficulty: Intermediate
Format: Text-to-Video / Image-to-Video
Target Audience: Animators, indie game devs, and experimental creators
Recommended Platform: TikTok / Instagram Reels / Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Reclaim imperfect handcrafted stop-motion charm instead of glossy smooth 60fps AI output.

## Visual Hook

Visible sculptor thumbprints shift at true 12fps stop-motion cadence across glowing copper gears.

## Creative Objective

Produce indie shorts, quirky SaaS explainers, and festival animation entries.

## Why This Concept Works

Authentic thumbprint clay texture and stepped 12fps timing feel unmistakably human.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Miniature thumbprint-textured clay inventor tinkering with tiny copper circuit gears
- `@PRODUCT_REFERENCE` (required): Authentic 12fps stop-motion plasticine clay aesthetic with visible thumbprints
- `@LOCATION_REFERENCE` (required): Handcrafted cardboard-and-balsa-wood miniature workshop lit by warm gooseneck bulb
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Miniature thumbprint-textured clay inventor tinkering with tiny copper circuit gears)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Handcrafted cardboard-and-balsa-wood miniature workshop lit by warm gooseneck bulb)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Authentic 12fps stop-motion plasticine clay aesthetic with visible thumbprints)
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
Clay inventor leans over tiny brass magnifying glass tightening a glowing copper coil.

Scene 2 (7–15s):
Duration: 8 seconds.
Miniature glass bulb pops bright warm amber as clay eyebrows lift in delight.

## Main Production Prompt

### A. Video Objective
Produce indie shorts, quirky SaaS explainers, and festival animation entries.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Miniature thumbprint-textured clay inventor tinkering with tiny copper circuit gears. Authentic 12fps stop-motion plasticine clay aesthetic with visible thumbprints.

### D. Environment, Physical Geography & Prop Continuity
Handcrafted cardboard-and-balsa-wood miniature workshop lit by warm gooseneck bulb. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Macro 65mm miniature tilt-shift framing stepped cleanly at 12fps cadence

### F. Lighting
Warm tabletop halogen lamp casting crisp miniature shadows across balsa workbench

### G. Motion, Physics & Action Timing
Clay inventor leans over tiny brass magnifying glass tightening a glowing copper coil. Miniature glass bulb pops bright warm amber as clay eyebrows lift in delight.

### H. Audio
Soft stepped clay squelch, tiny brass gear tick, cheerful vintage filament hum.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
smooth glossy 60fps interpolation, melting plasticine face, extra fingers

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

- Inspired by Stepped 12fps stop-motion AI workflows observed on Vimeo and Reddit, 2026-04. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

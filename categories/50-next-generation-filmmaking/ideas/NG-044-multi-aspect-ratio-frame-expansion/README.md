# NG-044: 4:3 Vintage-to-2.39 Scope Expand

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Experimental Camera Physics
Concept ID: NG-044
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video Outpainting Transition
Target Audience: Film directors, editors, and AIFM students
Recommended Platform: Vimeo / YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Use dynamic aspect-ratio expansion (à la Mommy / Everything Everywhere) for emotional release.

## Visual Hook

Black side mattes push gracefully outward mid-shot, widening a cramped 4:3 frame into epic scope.

## Creative Objective

Teach AIFM editors how aspect-ratio geometry amplifies emotional storytelling.

## Why This Concept Works

Expanding frame boundaries mid-shot creates visceral physical breath and awe.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Solitary musician standing on cliffside edge at sunset
- `@PRODUCT_REFERENCE` (required): Dynamic theatrical aspect-ratio expansion widening world mid-shot
- `@LOCATION_REFERENCE` (required): Narrow 4:3 claustrophobic misty cliff expanding smoothly to vast 2.39:1 coastal vista
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Solitary musician standing on cliffside edge at sunset)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Narrow 4:3 claustrophobic misty cliff expanding smoothly to vast 2.39:1 coastal vista)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Dynamic theatrical aspect-ratio expansion widening world mid-shot)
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
Subject stands confined inside narrow 4:3 center box facing misty sea cliff.

Scene 2 (7–15s):
Duration: 8 seconds.
Side frame borders glide cleanly outward, unveiling vast sunlit coastline and crashing surf.

## Main Production Prompt

### A. Video Objective
Teach AIFM editors how aspect-ratio geometry amplifies emotional storytelling.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Solitary musician standing on cliffside edge at sunset. Dynamic theatrical aspect-ratio expansion widening world mid-shot.

### D. Environment, Physical Geography & Prop Continuity
Narrow 4:3 claustrophobic misty cliff expanding smoothly to vast 2.39:1 coastal vista. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Steady 28mm slow pull-back synchronized with widening side matte expansion

### F. Lighting
Muted cool overcast cliffside warming brightly as wide sunset horizon opens

### G. Motion, Physics & Action Timing
Subject stands confined inside narrow 4:3 center box facing misty sea cliff. Side frame borders glide cleanly outward, unveiling vast sunlit coastline and crashing surf.

### H. Audio
Tight claustrophobic mono hum opening suddenly into lush wide stereo ocean wind.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
blurry outpainted side edges, jumping subject scale, mismatched horizon line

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

- Inspired by Dynamic aspect-ratio emotional reveals discussed in AI film workshops, 2026-06. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

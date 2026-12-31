# NG-066: Visual Bible Shot Consistency Sheet

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Multi-Shot Narrative Pipelines
Concept ID: NG-066
Duration: 20 seconds
Difficulty: Advanced
Format: Multi-Scene (@PERSON_REFERENCE + @LOCATION_REFERENCE)
Target Audience: AI production studios and AIFM students
Recommended Platform: YouTube / LinkedIn
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Demonstrate how Turnaround + Location Sheets guarantee multi-scale production continuity.

## Visual Hook

Wide drone, medium Steadicam, and macro pocket-watch insert—all locked to one identical visual bible.

## Creative Objective

Teach professional studio pipeline discipline to AIFM creators.

## Why This Concept Works

Proving multi-scale visual coherence is the gateway to commercial AI production.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Same detective in olive trench coat filmed across wide, medium, and macro insert shots
- `@PRODUCT_REFERENCE` (required): Matched color grade, wardrobe buttons, and prop continuity across 3 camera scales
- `@LOCATION_REFERENCE` (required): Consistent misty coastal lighthouse pier with matching wet basalt rocks
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Same detective in olive trench coat filmed across wide, medium, and macro insert shots)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Consistent misty coastal lighthouse pier with matching wet basalt rocks)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matched color grade, wardrobe buttons, and prop continuity across 3 camera scales)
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
24mm wide shot shows detective in olive trench standing near misty lighthouse pier.

Scene 2 (10–20s):
Duration: 10 seconds.
Cuts cleanly to 50mm medium and 100mm macro brass watch keeping exact coat texture.

## Main Production Prompt

### A. Video Objective
Teach professional studio pipeline discipline to AIFM creators.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Same detective in olive trench coat filmed across wide, medium, and macro insert shots. Matched color grade, wardrobe buttons, and prop continuity across 3 camera scales.

### D. Environment, Physical Geography & Prop Continuity
Consistent misty coastal lighthouse pier with matching wet basalt rocks. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Seamless 3-shot sequence: 24mm wide cliff -> 50mm shoulder -> 100mm brass watch insert

### F. Lighting
Identical cool overcast coastal daylight and wet rock speculars across all three shots

### G. Motion, Physics & Action Timing
24mm wide shot shows detective in olive trench standing near misty lighthouse pier. Cuts cleanly to 50mm medium and 100mm macro brass watch keeping exact coat texture.

### H. Audio
Consistent crashing coastal surf and misty wind across all cuts.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
changing coat color between cuts, shifting lighthouse architecture, extra fingers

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

- Inspired by Studio AI continuity-bible workflows taught across AIFM workshops, 2026-08. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

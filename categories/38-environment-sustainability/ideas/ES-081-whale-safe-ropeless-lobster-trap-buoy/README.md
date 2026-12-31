# ES-081: Pop-Up Ropeless Trap Protecting Right Whales At Sea

Category: Environment and Sustainability
Subcategory: Ocean & Marine Restoration
Concept ID: ES-081
Duration: 15 seconds
Difficulty: Intermediate
Format: Text-to-Video
Target Audience: Commercial fishers, marine conservationists
Recommended Platform: YouTube Shorts / LinkedIn
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Marine conservation tech balancing whale safety and fishing livelihoods.

## Visual Hook

Removing vertical buoy ropes from the ocean lets whales swim safely while fishers still haul traps.

## Creative Objective

Show practical ropeless gear preventing whale entanglement.

## Why This Concept Works

Seeing the clever underwater pop-up mechanism hooks engineering and ocean fans.

## Required References

- `@PRODUCT_REFERENCE` (required): Acoustic-release seafloor lobster trap inflating clean orange lift bag on command.
- `@LOCATION_REFERENCE` (required): Clear deep Atlantic coastal water transitioning smoothly to calm boat-side surface.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clear deep Atlantic coastal water transitioning smoothly to calm boat-side surface.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Acoustic-release seafloor lobster trap inflating clean orange lift bag on command.)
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
Clean seafloor trap rests rope-free on sandy bottom as whale glides safely above.

Scene 2 (7–15s):
Duration: 8 seconds.
Acoustic ping triggers bright orange lift bag, floating trap cleanly to waiting boat.

## Main Production Prompt

### A. Video Objective
Show practical ropeless gear preventing whale entanglement.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Acoustic-release seafloor lobster trap inflating clean orange lift bag on command..

### D. Environment, Physical Geography & Prop Continuity
Clear deep Atlantic coastal water transitioning smoothly to calm boat-side surface.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm underwater tracking shot watching trap lift smoothly toward sunlit surface.

### F. Lighting
Cool deep Atlantic blue-teal pierced by bright surface sunbeams.

### G. Motion, Physics & Action Timing
Clean seafloor trap rests rope-free on sandy bottom as whale glides safely above. Acoustic ping triggers bright orange lift bag, floating trap cleanly to waiting boat.

### H. Audio
Soft underwater acoustic *PING*, gentle rising bubbles, calm surface splash.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
tangled ghostly nets, injured wildlife, murky unreadable mud, watermark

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

- Inspired by Inspired by on-demand ropeless fishing gear trials (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

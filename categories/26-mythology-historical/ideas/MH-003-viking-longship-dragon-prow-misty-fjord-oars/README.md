# MH-003: Norse Dragon-Prow Longship Breaking Fjord Mist

Category: Mythology and Historical Cinematics
Subcategory: Norse Historical & Myth
Concept ID: MH-003
Duration: 15 seconds
Difficulty: Intermediate
Format: Text-to-Video
Target Audience: Viking history & epic cinema fans
Recommended Platform: YouTube, Vimeo, Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capture classic Northman / Vikings atmospheric naval dread and discipline.

## Visual Hook

Carved oak dragon prow parting thick silver fjord mist while sixteen wooden oars dip silently in unison.

## Creative Objective

Teach synchronized oar stroke ripples and dramatic prow emergence out of fog.

## Why This Concept Works

Dragon-prow longships emerging from cold fjord mist feel timelessly epic.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Row of fur-cloaked Norse oarsmen pulling heavy wooden oars in grim synchronized rhythm.
- `@PRODUCT_REFERENCE` (required): Clinker-built oak longship with carved wooden dragon prow slicing glassy dark fjord.
- `@LOCATION_REFERENCE` (required): Towering sheer misty Norwegian fjord cliffs at cold slate dawn.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Row of fur-cloaked Norse oarsmen pulling heavy wooden oars in grim synchronized rhythm.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Towering sheer misty Norwegian fjord cliffs at cold slate dawn.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clinker-built oak longship with carved wooden dragon prow slicing glassy dark fjord.)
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
Thick white fjord mist parts slowly revealing carved snarling oak dragon prow gliding forward.

Scene 2 (7–15s):
Duration: 8 seconds.
Sixteen wooden oars dip cleanly in synchronized rhythm propelling dark longship past sheer misty cliffs.

## Main Production Prompt

### A. Video Objective
Teach synchronized oar stroke ripples and dramatic prow emergence out of fog.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Row of fur-cloaked Norse oarsmen pulling heavy wooden oars in grim synchronized rhythm.. Clinker-built oak longship with carved wooden dragon prow slicing glassy dark fjord..

### D. Environment, Physical Geography & Prop Continuity
Towering sheer misty Norwegian fjord cliffs at cold slate dawn.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low water-level 35mm gimbal glide pacing right beside carved dragon head emerging from mist.

### F. Lighting
Cool slate-blue overcast Nordic dawn glinting off wet oak planks and iron shield bosses.

### G. Motion, Physics & Action Timing
Thick white fjord mist parts slowly revealing carved snarling oak dragon prow gliding forward. Sixteen wooden oars dip cleanly in synchronized rhythm propelling dark longship past sheer misty cliffs.

### H. Audio
Deep rhythmic wooden oar *creak-splash*, heavy muffled war-drum thud, cold fjord wind.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
horned plastic helmets cliché, modern fiberglass boat, distorted oars, watermark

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

- Inspired by Inspired by The Northman / Norse historical cinema studies on Vimeo (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

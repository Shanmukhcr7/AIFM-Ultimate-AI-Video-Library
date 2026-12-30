# AA-012: Downtown Fixed-Gear Bike Courier Narrow Gap Weave

Category: Action and Adventure
Subcategory: Urban Kinetic Chase
Concept ID: AA-012
Duration: 10 seconds
Difficulty: Intermediate
Format: Text-to-Video + Image-to-Video
Target Audience: Cycling, urban action & cinema fans
Recommended Platform: TikTok, Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capture breathless urban street-cycling kinetic speed.

## Visual Hook

Slicing cleanly between two yellow city cabs at full sprint into a narrow brick side-alley.

## Creative Objective

Teach tight low-wheel-height tracking and rhythmic city motion blur.

## Why This Concept Works

Premium-rush style fixed-gear weaving radiates pure city adrenaline.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A focused 25-year-old bike messenger in sling pack and helmet sprinting out-of-saddle through yellow cabs.
- `@PRODUCT_REFERENCE` (required): Sleek matte-dark track bicycle carving razor-tight city traffic gaps.
- `@LOCATION_REFERENCE` (required): Wet sunlit downtown concrete avenue flanked by yellow taxis and brick alleys.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A focused 25-year-old bike messenger in sling pack and helmet sprinting out-of-saddle through yellow cabs.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Wet sunlit downtown concrete avenue flanked by yellow taxis and brick alleys.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-dark track bicycle carving razor-tight city traffic gaps.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–5s):
Duration: 5 seconds.
Messenger stands pedaling furiously down congested avenue, banking smoothly toward narrow gap.

Scene 2 (5–10s):
Duration: 5 seconds.
Cyclist slips cleanly between gleaming cab mirrors and whips sharply into sunlit brick alleyway.

## Main Production Prompt

### A. Video Objective
Teach tight low-wheel-height tracking and rhythmic city motion blur.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A focused 25-year-old bike messenger in sling pack and helmet sprinting out-of-saddle through yellow cabs.. Sleek matte-dark track bicycle carving razor-tight city traffic gaps..

### D. Environment, Physical Geography & Prop Continuity
Wet sunlit downtown concrete avenue flanked by yellow taxis and brick alleys.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low 24mm gimbal chase inches behind spinning rear tire whipping cleanly into side alley.

### F. Lighting
Crisp late-afternoon city street sunbeams slicing between tall brick buildings.

### G. Motion, Physics & Action Timing
Messenger stands pedaling furiously down congested avenue, banking smoothly toward narrow gap. Cyclist slips cleanly between gleaming cab mirrors and whips sharply into sunlit brick alleyway.

### H. Audio
Crisp bike hub buzz, quick skid tire chirp, brief muffled taxi horn fading behind.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
bloody car crash collision, warped bicycle wheels, extra limbs, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 5s / 5s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by NYC fixed-gear alleycat race reels on YouTube (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

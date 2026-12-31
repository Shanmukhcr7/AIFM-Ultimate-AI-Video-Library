# BA-088: Personalized Messy Desk To Dream Studio

Category: Before-and-After Transformations
Subcategory: Personalized Transformations
Concept ID: BA-088
Duration: 15 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: YouTubers, creators, AIFM students
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Personalized creator-milestone glow-up celebrating upgrading workspace around @PERSON_REFERENCE.

## Visual Hook

@PERSON_REFERENCE sweeps one hand across a cramped messy desk unveiling a glowing dream studio.

## Creative Objective

Teach stationary seated @PERSON_REFERENCE identity lock while entire background upgrades.

## Why This Concept Works

Workspace milestone reveals resonate deeply with growing creator communities.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator likeness (@PERSON_REFERENCE) seated at cramped messy desk waving hand to reveal warm dream studio.
- `@PRODUCT_REFERENCE` (required): Cluttered bare table transforming cleanly around @PERSON_REFERENCE into pro mic & warm studio.
- `@LOCATION_REFERENCE` (required): Creator desk corner (@LOCATION_REFERENCE).
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator likeness (@PERSON_REFERENCE) seated at cramped messy desk waving hand to reveal warm dream studio.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Creator desk corner (@LOCATION_REFERENCE).)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Cluttered bare table transforming cleanly around @PERSON_REFERENCE into pro mic & warm studio.)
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
@PERSON_REFERENCE sits cramped amid tangled wires and bare white wall gesturing playfully.

Scene 2 (7–15s):
Duration: 8 seconds.
Hand sweeps across frame—room upgrades cleanly around @PERSON_REFERENCE into pro acoustic studio speaking @VOICE_REFERENCE.

## Main Production Prompt

### A. Video Objective
Teach stationary seated @PERSON_REFERENCE identity lock while entire background upgrades.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator likeness (@PERSON_REFERENCE) seated at cramped messy desk waving hand to reveal warm dream studio.. Cluttered bare table transforming cleanly around @PERSON_REFERENCE into pro mic & warm studio..

### D. Environment, Physical Geography & Prop Continuity
Creator desk corner (@LOCATION_REFERENCE).. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm steady across-desk angle keeping @PERSON_REFERENCE seated position identical.

### F. Lighting
Harsh cool bedroom bulb snapping smoothly into warm studio key + amber shelf glow.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE sits cramped amid tangled wires and bare white wall gesturing playfully. Hand sweeps across frame—room upgrades cleanly around @PERSON_REFERENCE into pro acoustic studio speaking @VOICE_REFERENCE.

### H. Audio
Tiny cramped desk clink morphing into rich studio boom mic @VOICE_REFERENCE greeting.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
creator face changing across cut, floating microphone, extra arms, watermark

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

- Inspired by AIFM personalized creator-studio glow-up workflow (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

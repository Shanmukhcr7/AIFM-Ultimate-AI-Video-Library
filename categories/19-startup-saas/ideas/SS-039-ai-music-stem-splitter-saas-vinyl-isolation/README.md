# SS-039: Audio AI Stem-Splitter SaaS Studio Track Isolation

Category: Startup and SaaS Commercials
Subcategory: Audio & Creator SaaS
Concept ID: SS-039
Duration: 10 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Music producers, podcasters, video editors
Recommended Platform: TikTok, Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Demonstrate AI audio stem separation tactiley through a 4-fader physical metaphor.

## Visual Hook

Sliding a single physical fader to isolate crystal-clear solo vocals from a full dense band mix.

## Creative Objective

Drive creator trials for AI audio cleanup and stem-splitting SaaS.

## Why This Concept Works

Hearing/seeing four colored stems isolate cleanly one by one is immediately convincing.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Producer's hand sliding one sleek anodized fader smoothly upward on a compact studio controller.
- `@PRODUCT_REFERENCE` (required): Minimalist brushed-aluminum 4-channel fader controller glowing subtle amber, cyan, emerald, and violet.
- `@LOCATION_REFERENCE` (required): Warm dimly lit boutique audio studio desk with vintage studio monitors.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Producer's hand sliding one sleek anodized fader smoothly upward on a compact studio controller.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm dimly lit boutique audio studio desk with vintage studio monitors.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist brushed-aluminum 4-channel fader controller glowing subtle amber, cyan, emerald, and violet.)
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
Four colored fader LEDs glow softly in harmony while full music mix plays warmly.

Scene 2 (5–10s):
Duration: 5 seconds.
Fingertips pull three faders smoothly down, leaving only the crisp glowing cyan vocal channel singing cleanly.

## Main Production Prompt

### A. Video Objective
Drive creator trials for AI audio cleanup and stem-splitting SaaS.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Producer's hand sliding one sleek anodized fader smoothly upward on a compact studio controller.. Minimalist brushed-aluminum 4-channel fader controller glowing subtle amber, cyan, emerald, and violet..

### D. Environment, Physical Geography & Prop Continuity
Warm dimly lit boutique audio studio desk with vintage studio monitors.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Tight 85mm tabletop push-in across the four glowing minimalist fader slots.

### F. Lighting
Warm cozy studio lamp glow balanced with crisp subtle colored LED fader strips.

### G. Motion, Physics & Action Timing
Four colored fader LEDs glow softly in harmony while full music mix plays warmly. Fingertips pull three faders smoothly down, leaving only the crisp glowing cyan vocal channel singing cleanly.

### H. Audio
Smooth real-time audio crossfade from full warm acoustic mix to crystal-clear isolated solo vocal.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
garbled distorted faders, extra fingers, neon RGB gamer mess, watermark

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

- Inspired by Inspired by Lalal.ai/Moises audio SaaS reels on TikTok & YouTube Shorts (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

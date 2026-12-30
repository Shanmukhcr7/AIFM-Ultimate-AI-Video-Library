# CB-013: Coworking Hospitality Lobby Concierge Welcome

Category: Corporate and Business Promotions
Subcategory: Commercial Real Estate & Workspace
Concept ID: CB-013
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video + Reference-to-Video
Target Audience: Remote teams, hybrid enterprises, founders
Recommended Platform: Instagram Reels, LinkedIn, Google Business
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Reframe flexible office space as elevated hospitality rather than sterile cubicles.

## Visual Hook

Smooth one-take greeting at a sun-drenched travertine desk that feels like a five-star boutique hotel.

## Creative Objective

Drive enterprise membership tours and day-pass bookings.

## Why This Concept Works

Hospitality-first visuals differentiate premium workspaces from commodity desk rentals.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A warm, stylish 29-year-old community manager in an olive linen blazer handing a matte-black NFC keycard to a visiting founder.
- `@PRODUCT_REFERENCE` (required): Matte-black member access card with subtle debossed metallic logo and artisanal pour-over coffee.
- `@LOCATION_REFERENCE` (required): Boutique hospitality-grade coworking lobby with travertine reception desk, warm oak slats, lush fiddle-leaf figs.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A warm, stylish 29-year-old community manager in an olive linen blazer handing a matte-black NFC keycard to a visiting founder.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Boutique hospitality-grade coworking lobby with travertine reception desk, warm oak slats, lush fiddle-leaf figs.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-black member access card with subtle debossed metallic logo and artisanal pour-over coffee.)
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
Community manager greets visiting founder warmly across the travertine desk, sliding a matte-black keycard forward.

Scene 2 (7–15s):
Duration: 8 seconds.
Founder walks past the espresso bar into a quiet glass-partitioned sunlit workspace lounge.

## Main Production Prompt

### A. Video Objective
Drive enterprise membership tours and day-pass bookings.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A warm, stylish 29-year-old community manager in an olive linen blazer handing a matte-black NFC keycard to a visiting founder.. Matte-black member access card with subtle debossed metallic logo and artisanal pour-over coffee..

### D. Environment, Physical Geography & Prop Continuity
Boutique hospitality-grade coworking lobby with travertine reception desk, warm oak slats, lush fiddle-leaf figs.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth Steadicam approach from lobby entrance curving behind the reception desk toward sunlit lounge.

### F. Lighting
Warm afternoon sunlight streaming through tall arched windows, soft brass pendant practicals.

### G. Motion, Physics & Action Timing
Community manager greets visiting founder warmly across the travertine desk, sliding a matte-black keycard forward. Founder walks past the espresso bar into a quiet glass-partitioned sunlit workspace lounge.

### H. Audio
Warm espresso grinder murmur, gentle welcoming greeting, soft ambient acoustic lounge tone.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
distorted faces, extra fingers on keycard, flickering shadows, cluttered wires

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

- Inspired by Inspired by boutique workspace brand films on Instagram Reels (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

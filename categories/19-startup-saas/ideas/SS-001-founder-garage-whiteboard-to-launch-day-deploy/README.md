# SS-001: Founder Late-Night Deploy to Morning Launch Calm

Category: Startup and SaaS Commercials
Subcategory: Product Launch & Founder Story
Concept ID: SS-001
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video + Reference-to-Video
Target Audience: Early adopters, Product Hunt community, seed investors
Recommended Platform: X/Twitter, LinkedIn, Product Hunt
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capture the authentic emotional relief of shipping v1.0 without cringey hype explosions.

## Visual Hook

Fingertip pressing Enter on a silver keyboard as warm night desk light shifts seamlessly into bright morning launch sun.

## Creative Objective

Generate organic shares and authentic sign-ups for a startup launch day.

## Why This Concept Works

Every builder recognizes the quiet night-to-morning deploy moment; authenticity drives shares.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE — a 27-year-old startup founder in a charcoal hoodie holding a ceramic mug, leaning calmly over a warm lit desk.
- `@PRODUCT_REFERENCE` (required): Sleek silver laptop displaying a clean emerald 'Deploy Complete' status bar.
- `@LOCATION_REFERENCE` (required): Minimalist sunlit studio apartment desk transitioning from warm late-night tungsten lamp to crisp morning window rays.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE — a 27-year-old startup founder in a charcoal hoodie holding a ceramic mug, leaning calmly over a warm lit desk.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist sunlit studio apartment desk transitioning from warm late-night tungsten lamp to crisp morning window rays.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek silver laptop displaying a clean emerald 'Deploy Complete' status bar.)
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
Founder presses Enter firmly on the silver laptop in warm desk-lamp glow as coffee steam curls beside.

Scene 2 (7–15s):
Duration: 8 seconds.
Warm morning sunbeams wash across the room as founder leans back calmly, smiling softly at the screen.

## Main Production Prompt

### A. Video Objective
Generate organic shares and authentic sign-ups for a startup launch day.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE — a 27-year-old startup founder in a charcoal hoodie holding a ceramic mug, leaning calmly over a warm lit desk.. Sleek silver laptop displaying a clean emerald 'Deploy Complete' status bar..

### D. Environment, Physical Geography & Prop Continuity
Minimalist sunlit studio apartment desk transitioning from warm late-night tungsten lamp to crisp morning window rays.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Close 50mm side-angle dolly push across desk from keyboard fingertip up to founder's calm smile.

### F. Lighting
Warm 2700K desk lamp transitioning cleanly into crisp golden 5000K morning sunlight.

### G. Motion, Physics & Action Timing
Founder presses Enter firmly on the silver laptop in warm desk-lamp glow as coffee steam curls beside. Warm morning sunbeams wash across the room as founder leans back calmly, smiling softly at the screen.

### H. Audio
Decisive tactile Enter key click, gentle morning city birdsong, quiet exhale.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cliche green hacker code, garbled laptop text, extra fingers, flickering lamp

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

- Inspired by Inspired by top-voted Product Hunt launch films on X/Twitter (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

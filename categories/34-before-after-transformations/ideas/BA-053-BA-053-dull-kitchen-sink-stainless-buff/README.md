# BA-053: Scratched Steel Sink To Mirror Polish

Category: Before-and-After Transformations
Subcategory: Cleaning & Detailing
Concept ID: BA-053
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Home cleaning ASMR creators, kitchen care brands
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Quick relatable kitchen-reset transformation satisfying CleanTok audiences.

## Visual Hook

Chalky hard-water spots buff cleanly away leaving a sparkling mirror-clean stainless sink.

## Creative Objective

Teach realistic hard-water haze turning crisply into beading water on polished steel.

## Why This Concept Works

CleanTok sink-reset reveals are evergreen daily-routine hits.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Hand (@PERSON_REFERENCE) turning chrome faucet on over freshly buffed spotless stainless basin.
- `@PRODUCT_REFERENCE` (required): Water-spotted dull scratched steel sink gleaming into sparkling mirror-clean basin.
- `@LOCATION_REFERENCE` (required): Bright morning apartment kitchen counter.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (@PERSON_REFERENCE) turning chrome faucet on over freshly buffed spotless stainless basin.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright morning apartment kitchen counter.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Water-spotted dull scratched steel sink gleaming into sparkling mirror-clean basin.)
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
Dull chalky hard-water spots and soap residue coat stainless kitchen sink.

Scene 2 (5–10s):
Duration: 5 seconds.
Cloth sweeps clean revealing mirror-bright steel as crystal tap water beads neatly down drain.

## Main Production Prompt

### A. Video Objective
Teach realistic hard-water haze turning crisply into beading water on polished steel.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Hand (@PERSON_REFERENCE) turning chrome faucet on over freshly buffed spotless stainless basin.. Water-spotted dull scratched steel sink gleaming into sparkling mirror-clean basin..

### D. Environment, Physical Geography & Prop Continuity
Bright morning apartment kitchen counter.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm over-sink angle locking stainless faucet and basin corners.

### F. Lighting
Bright morning kitchen window sparkling crisply off buffed stainless steel.

### G. Motion, Physics & Action Timing
Dull chalky hard-water spots and soap residue coat stainless kitchen sink. Cloth sweeps clean revealing mirror-bright steel as crystal tap water beads neatly down drain.

### H. Audio
Soft towel buff *SHHH*, crisp clear running tap water splash.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
clogged dirty food mess, melting faucet, extra hands, watermark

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

- Inspired by Inspired by CleanTok stainless-sink reset videos (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

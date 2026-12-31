# WE-038: Opening Velvet Box Of Heritage Kundan Choker

Category: Wedding and Event Promotions
Subcategory: Wedding Fashion, Jewelry & Styling
Concept ID: WE-038
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Bridal jewelers, Indian wedding stylists, AIFM students
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Opulent jewelry reveal for bridal styling and heritage jeweler ads.

## Visual Hook

Deep emerald velvet parts smoothly to reveal handcrafted uncut Kundan gold catching morning light.

## Creative Objective

Keep fine pearl drops and uncut Kundan facets razor-sharp without shimmer flicker.

## Why This Concept Works

Slow velvet-box jewelry reveals trigger instant bridal bookmarking.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE hands gently lifting lid of deep emerald velvet bridal jewelry box.
- `@PRODUCT_REFERENCE` (required): Handcrafted 22k gold Kundan-and-pearl bridal choker with matching chandbali earrings.
- `@LOCATION_REFERENCE` (required): Warm sunlit heritage dressing vanity beside carved wooden mirror.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE hands gently lifting lid of deep emerald velvet bridal jewelry box.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit heritage dressing vanity beside carved wooden mirror.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Handcrafted 22k gold Kundan-and-pearl bridal choker with matching chandbali earrings.)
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
@PERSON_REFERENCE fingers unlatch small antique brass clasp on emerald velvet box.

Scene 2 (5–10s):
Duration: 5 seconds.
Lid lifts smoothly revealing gleaming Kundan-and-pearl choker resting cleanly on cream silk.

## Main Production Prompt

### A. Video Objective
Keep fine pearl drops and uncut Kundan facets razor-sharp without shimmer flicker.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE hands gently lifting lid of deep emerald velvet bridal jewelry box.. Handcrafted 22k gold Kundan-and-pearl bridal choker with matching chandbali earrings..

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit heritage dressing vanity beside carved wooden mirror.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm shallow-depth macro push as velvet lid opens toward sunlit mirror.

### F. Lighting
Soft warm morning window side light sparking crisp highlights across gold and pearls.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE fingers unlatch small antique brass clasp on emerald velvet box. Lid lifts smoothly revealing gleaming Kundan-and-pearl choker resting cleanly on cream silk.

### H. Audio
Crisp tiny brass clasp *CLICK*, soft velvet hush, delicate pearl shimmer chime.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
blurry melted gold blobs, plastic fake beads, extra fingers, watermark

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

- Inspired by Inspired by Jaipur heritage Kundan bridal jewelry reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

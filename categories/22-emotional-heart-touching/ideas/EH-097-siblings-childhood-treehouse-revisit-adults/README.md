# EH-097: Adult Siblings Climbing Back Into Childhood Treehouse

Category: Emotional and Heart-Touching Stories
Subcategory: Nostalgia & Sibling Bond
Concept ID: EH-097
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: All emotional & nostalgic audiences
Recommended Platform: Instagram Reels, YouTube, TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capture bittersweet adult nostalgia reconnecting with childhood roots.

## Visual Hook

Twenty years grown, squeezing awkwardly back into the old backyard treehouse one last time before moving.

## Creative Objective

Teach warm golden autumn foliage light and genuine playful sibling laughter.

## Why This Concept Works

Re-visiting cramped childhood fortresses as grownups evokes instant wistful smiles.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A 32-year-old brother and 29-year-old sister in adult coats laughing squeezing playfully into a weathered backyard wooden treehouse.
- `@PRODUCT_REFERENCE` (required): Weathered timber rope ladder and sunlit oak tree branches.
- `@LOCATION_REFERENCE` (required): Golden autumn backyard oak treehouse overlooking childhood lawn.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A 32-year-old brother and 29-year-old sister in adult coats laughing squeezing playfully into a weathered backyard wooden treehouse.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Golden autumn backyard oak treehouse overlooking childhood lawn.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Weathered timber rope ladder and sunlit oak tree branches.)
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
Adult brother and sister climb weathered wooden ladder carefully, groaning playfully at cramped height.

Scene 2 (7–15s):
Duration: 8 seconds.
Both sit shoulder-to-shoulder looking out small wooden window over sunlit yard laughing warmly.

## Main Production Prompt

### A. Video Objective
Teach warm golden autumn foliage light and genuine playful sibling laughter.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A 32-year-old brother and 29-year-old sister in adult coats laughing squeezing playfully into a weathered backyard wooden treehouse.. Weathered timber rope ladder and sunlit oak tree branches..

### D. Environment, Physical Geography & Prop Continuity
Golden autumn backyard oak treehouse overlooking childhood lawn.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 35mm upward arc through autumn oak leaves framing laughing adult siblings peering out.

### F. Lighting
Warm golden late-afternoon autumn sunbeams filtering through amber oak leaves.

### G. Motion, Physics & Action Timing
Adult brother and sister climb weathered wooden ladder carefully, groaning playfully at cramped height. Both sit shoulder-to-shoulder looking out small wooden window over sunlit yard laughing warmly.

### H. Audio
Creaking old treehouse boards, authentic nostalgic laughter, crisp autumn wind.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
collapsing crashing treehouse, distorted faces, extra limbs, watermark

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

- Inspired by Inspired by childhood-home goodbye reels on TikTok & Instagram (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

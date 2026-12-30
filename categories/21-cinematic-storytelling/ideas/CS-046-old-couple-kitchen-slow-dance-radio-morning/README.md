# CS-046: Elderly Couple Morning Kitchen Slow Dance

Category: Cinematic Storytelling
Subcategory: Tender Love Story
Concept ID: CS-046
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: All narrative & emotional story audiences
Recommended Platform: Instagram Reels, TikTok, YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrate enduring lifelong tenderness through ordinary morning choreography.

## Visual Hook

Seventy-five years old, still swaying slowly in bathrobes while morning tea water boils.

## Creative Objective

Teach gentle naturalistic elderly movement and warm nostalgic kitchen lighting.

## Why This Concept Works

Quiet enduring love in a morning kitchen brings instant warm smiles worldwide.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A loving 75-year-old husband and 73-year-old wife in cozy bathrobes swaying gently beside morning stove.
- `@PRODUCT_REFERENCE` (required): Whistling enamel kettle and warm sunlit vintage kitchen table.
- `@LOCATION_REFERENCE` (required): Warm sunlit retro neighborhood kitchen with patterned curtains and morning steam.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A loving 75-year-old husband and 73-year-old wife in cozy bathrobes swaying gently beside morning stove.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit retro neighborhood kitchen with patterned curtains and morning steam.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Whistling enamel kettle and warm sunlit vintage kitchen table.)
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
Husband takes wife's flour-dusted hand gently beside the stove as vintage radio hums softly.

Scene 2 (7–15s):
Duration: 8 seconds.
Both sway unhurriedly in golden morning sunlight, resting foreheads warmly together with soft laughs.

## Main Production Prompt

### A. Video Objective
Teach gentle naturalistic elderly movement and warm nostalgic kitchen lighting.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A loving 75-year-old husband and 73-year-old wife in cozy bathrobes swaying gently beside morning stove.. Whistling enamel kettle and warm sunlit vintage kitchen table..

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit retro neighborhood kitchen with patterned curtains and morning steam.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 50mm gentle arc past sunlit kitchen curtains framing the swaying couple.

### F. Lighting
Warm crisp golden morning sunbeams streaming across patterned linoleum and kettle steam.

### G. Motion, Physics & Action Timing
Husband takes wife's flour-dusted hand gently beside the stove as vintage radio hums softly. Both sway unhurriedly in golden morning sunlight, resting foreheads warmly together with soft laughs.

### H. Audio
Warm distant vintage crooner on kitchen radio, gentle boiling kettle murmur, soft chuckle.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
uncanny plastic-smooth elderly skin, stiff robot arms, extra limbs, watermark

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

- Inspired by Inspired by tender lifelong-love shorts on TikTok & Vimeo (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

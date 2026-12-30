# CB-007: Employer Branding Studio Collaborative Whiteboard Energy

Category: Corporate and Business Promotions
Subcategory: Employer Branding & HR
Concept ID: CB-007
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video + Reference-to-Video
Target Audience: Senior engineering & design job candidates
Recommended Platform: LinkedIn, Careers Page, Instagram
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Show authentic cross-functional teamwork without staged stock-photo stiffness.

## Visual Hook

Genuine mid-laugh breakthrough moment as a teammate circles a key node on the glass wall.

## Creative Objective

Attract top talent by conveying psychological safety, autonomy, and creative momentum.

## Why This Concept Works

Candidates spot fake corporate smiles instantly; natural candid body language converts far better.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Three diverse product builders (late 20s–30s) in smart-casual knitwear and denim gathered naturally around a glass wall.
- `@PRODUCT_REFERENCE` (required): Clean hand-drawn system architecture diagram in black and teal dry-erase markers on frosted glass.
- `@LOCATION_REFERENCE` (required): Bright modern Scandinavian-style studio office with indoor olive trees, oak tables, and warm daylight.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Three diverse product builders (late 20s–30s) in smart-casual knitwear and denim gathered naturally around a glass wall.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright modern Scandinavian-style studio office with indoor olive trees, oak tables, and warm daylight.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clean hand-drawn system architecture diagram in black and teal dry-erase markers on frosted glass.)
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
One teammate sketches a clean flow arrow on glass while two colleagues lean in thoughtfully, nodding.

Scene 2 (7–15s):
Duration: 8 seconds.
They exchange a genuine smile of alignment as camera gently pulls back to show the airy sunlit studio.

## Main Production Prompt

### A. Video Objective
Attract top talent by conveying psychological safety, autonomy, and creative momentum.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Three diverse product builders (late 20s–30s) in smart-casual knitwear and denim gathered naturally around a glass wall.. Clean hand-drawn system architecture diagram in black and teal dry-erase markers on frosted glass..

### D. Environment, Physical Geography & Prop Continuity
Bright modern Scandinavian-style studio office with indoor olive trees, oak tables, and warm daylight.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Handheld-style smooth 35mm documentary orbit around the trio, soft foreground plant framing.

### F. Lighting
Bright diffused north-facing window light, warm oak bounce, natural skin tones without harsh contrast.

### G. Motion, Physics & Action Timing
One teammate sketches a clean flow arrow on glass while two colleagues lean in thoughtfully, nodding. They exchange a genuine smile of alignment as camera gently pulls back to show the airy sunlit studio.

### H. Audio
Crisp dry-erase marker squeak, warm muffled studio chatter, gentle acoustic room tone.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
uncanny forced grins, extra limbs, gibberish marker text floating in air, stiff mannequin poses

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

- Inspired by Inspired by top tech employer brand reels on LinkedIn (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

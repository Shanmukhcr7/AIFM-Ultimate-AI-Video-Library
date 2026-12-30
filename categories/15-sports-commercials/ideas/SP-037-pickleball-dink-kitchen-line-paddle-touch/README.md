# SP-037: The Crisp Sunlit Pickleball Kitchen-Line Soft Dink

Category: Sports Commercials
Subcategory: Racquet & Court Precision
Concept ID: SP-037
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Social racquet players and active adults aged 22–65
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit navy-and-sage outdoor pickleball court (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` cushions a soft cross-court dink off a raw carbon paddle (`@PRODUCT_REFERENCE`) inches over the net.

## Visual Hook

Soft hands at the kitchen line lift a perforated neon ball barely inches over net tape—forcing a defensive pop-up.

## Creative Objective

Show finesse kitchen-line strategy for booming social racquet clubs.

## Why This Concept Works

Soft kitchen-line dink control separates smart players from bashers.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Player (`@PERSON_REFERENCE`) crouched lightly at non-volley kitchen line wearing crisp athletic polo
- `@PRODUCT_REFERENCE` (required): Raw carbon-fiber matte-black pickleball paddle (`@PRODUCT_REFERENCE`) lofting a bright perforated neon-green ball softly over net
- `@LOCATION_REFERENCE` (required): Sunlit modern neighborhood outdoor pickleball court (`@LOCATION_REFERENCE`) painted navy and sage
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Player (`@PERSON_REFERENCE`) crouched lightly at non-volley kitchen line wearing crisp athletic polo)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit modern neighborhood outdoor pickleball court (`@LOCATION_REFERENCE`) painted navy and sage)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Raw carbon-fiber matte-black pickleball paddle (`@PRODUCT_REFERENCE`) lofting a bright perforated neon-green ball softly over net)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–4s):
Duration: 4 seconds.
0–4s: Tight 85mm net-level view as `@PERSON_REFERENCE` bends knees quietly behind kitchen line.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, matte carbon `@PRODUCT_REFERENCE` lifts perforated neon ball cleanly over net tape.

## Main Production Prompt

### A. Video Objective
Show finesse kitchen-line strategy for booming social racquet clubs.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Player (`@PERSON_REFERENCE`) crouched lightly at non-volley kitchen line wearing crisp athletic polo. Raw carbon-fiber matte-black pickleball paddle (`@PRODUCT_REFERENCE`) lofting a bright perforated neon-green ball softly over net.

### D. Environment, Physical Geography & Prop Continuity
Sunlit modern neighborhood outdoor pickleball court (`@LOCATION_REFERENCE`) painted navy and sage. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm prime locked along top net tape framing soft paddle touch, 24fps.

### F. Lighting
Bright crisp 4900K morning court sunlight highlighting bright ball and carbon face.

### G. Motion, Physics & Action Timing
0–4s: Tight 85mm net-level view as `@PERSON_REFERENCE` bends knees quietly behind kitchen line. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, matte carbon `@PRODUCT_REFERENCE` lifts perforated neon ball cleanly over net tape.

### H. Audio
Crisp unmistakable hollow polymer pickleball pop and quiet morning court breeze. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid bent rubbery paddle, extra balls, garbled court sponsors, or distorted hands.

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 4s / 4s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by 2026 modern outdoor pickleball kitchen dink Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

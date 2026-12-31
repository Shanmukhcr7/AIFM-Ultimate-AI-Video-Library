# NG-100: AIFM Capstone Cinema Manifesto

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Capstone Next-Gen Production
Concept ID: NG-100
Duration: 45 seconds
Difficulty: Advanced
Format: Personalised (@PERSON_REFERENCE + @VOICE_REFERENCE + @PREVIOUS_SCENE_LAST_FRAME)
Target Audience: AIFM students worldwide, filmmakers, and open-source contributors
Recommended Platform: YouTube / Vimeo / LinkedIn / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

The 5,000th concept capstone of the AIFM – Ultimate AI Video Library: proving anyone anywhere with a story, a clear prompt, and ethical references can direct cinema.

## Visual Hook

One student opens a blank notebook at a sunlit desk—and walks straight into four complete cinema worlds.

## Creative Objective

Inspire AIFM students across India and globally to turn ideas into disciplined, original AI films.

## Why This Concept Works

Anchoring epic AI worlds back to a humble creator's desk closes the entire 5,000-concept library with heart and purpose.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Filmmaker (@PERSON_REFERENCE) walking from modest sunlit bedroom desk through 4 cinematic worlds
- `@PRODUCT_REFERENCE` (required): Complete AIFM workflow synthesis: Character Sheet -> Empty Location Sheet -> Chained Scenes
- `@LOCATION_REFERENCE` (required): Modest sunlit student desk in India opening seamlessly into rain-washed neon alley, alpine peak, and film premiere
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Filmmaker (@PERSON_REFERENCE) walking from modest sunlit bedroom desk through 4 cinematic worlds)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Modest sunlit student desk in India opening seamlessly into rain-washed neon alley, alpine peak, and film premiere)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Complete AIFM workflow synthesis: Character Sheet -> Empty Location Sheet -> Chained Scenes)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–22s, Scene 2: 22–45s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–22s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (22–45s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–22s):
Duration: 22 seconds.
At a modest sunlit wooden desk, @PERSON_REFERENCE closes a notebook and steps calmly toward the bright doorway.

Scene 2 (22–45s):
Duration: 23 seconds.
Chained via @PREVIOUS_SCENE_LAST_FRAME, they stride smoothly through rain-washed city lights and snowy ridge into a glowing cinema hall.

## Main Production Prompt

### A. Video Objective
Inspire AIFM students across India and globally to turn ideas into disciplined, original AI films.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Filmmaker (@PERSON_REFERENCE) walking from modest sunlit bedroom desk through 4 cinematic worlds. Complete AIFM workflow synthesis: Character Sheet -> Empty Location Sheet -> Chained Scenes.

### D. Environment, Physical Geography & Prop Continuity
Modest sunlit student desk in India opening seamlessly into rain-washed neon alley, alpine peak, and film premiere. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Continuous 35mm Steadicam push-in from student desk -> @PREVIOUS_SCENE_LAST_FRAME doorway wipe -> wide crane rise

### F. Lighting
Warm morning Indian sunlight transitioning coherently across neon rain, crisp alpine dawn, and warm theater projector beam

### G. Motion, Physics & Action Timing
At a modest sunlit wooden desk, @PERSON_REFERENCE closes a notebook and steps calmly toward the bright doorway. Chained via @PREVIOUS_SCENE_LAST_FRAME, they stride smoothly through rain-washed city lights and snowy ridge into a glowing cinema hall.

### H. Audio
Warm hopeful voiceover (@VOICE_REFERENCE) anchored by natural footsteps, subtle rain, wind, and warm orchestral swell.

### I. Ending
Clean, balanced hero composition at 45s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
breaking facial identity across worlds, jarring cuts, watermark clutter, stiff robotic posture

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 22s / 23s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Capstone synthesis of AIFM – Ultimate AI Video Library narrative, continuity, and ethical workflow standards, 2026-08. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

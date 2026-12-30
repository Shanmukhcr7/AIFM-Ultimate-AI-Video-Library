# FS-034: Starship Observation Dome Solo Violinist Facing Nebula

Category: Fantasy and Science Fiction
Subcategory: Poetic Space Opera
Concept ID: FS-034
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Sci-fi cinema & music-video fans
Recommended Platform: YouTube, Vimeo, Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Contrast intimate timeless wooden instrument against infinite cosmic expanse.

## Visual Hook

Solitary wooden violin glowing softly in the light of a swirling purple-gold nebula outside starship glass.

## Creative Objective

Teach warm nebula reflection on curved observation glass and violin varnish.

## Why This Concept Works

Human music echoing quietly before infinite cosmic beauty feels transcendent.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A serene ship officer in sleek dark tunic playing acoustic violin standing before colossal floor-to-ceiling observation glass.
- `@PRODUCT_REFERENCE` (required): Hand-carved wooden violin reflecting luminous violet-gold cosmic nebula light.
- `@LOCATION_REFERENCE` (required): Silent dark curved starship observation gallery overlooking swirling cosmic nebula clouds.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A serene ship officer in sleek dark tunic playing acoustic violin standing before colossal floor-to-ceiling observation glass.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Silent dark curved starship observation gallery overlooking swirling cosmic nebula clouds.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-carved wooden violin reflecting luminous violet-gold cosmic nebula light.)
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
Violinist draws slow expressive bow stroke alone inside dim curved observation deck.

Scene 2 (7–15s):
Duration: 8 seconds.
Camera orbits wide revealing swirling cosmic dust pillars glowing vividly outside endless window.

## Main Production Prompt

### A. Video Objective
Teach warm nebula reflection on curved observation glass and violin varnish.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A serene ship officer in sleek dark tunic playing acoustic violin standing before colossal floor-to-ceiling observation glass.. Hand-carved wooden violin reflecting luminous violet-gold cosmic nebula light..

### D. Environment, Physical Geography & Prop Continuity
Silent dark curved starship observation gallery overlooking swirling cosmic nebula clouds.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 35mm Steadicam arc orbiting behind violinist out toward swirling luminous nebula.

### F. Lighting
Soft dark interior rimmed dramatically by luminous violet and gold nebula light through tall glass.

### G. Motion, Physics & Action Timing
Violinist draws slow expressive bow stroke alone inside dim curved observation deck. Camera orbits wide revealing swirling cosmic dust pillars glowing vividly outside endless window.

### H. Audio
Haunting solo acoustic violin sustain echoing softly inside empty metal deck.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cheesy space lasers fighting outside, warped violin, extra fingers, watermark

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

- Inspired by Inspired by poetic space-opera vignettes on Vimeo (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

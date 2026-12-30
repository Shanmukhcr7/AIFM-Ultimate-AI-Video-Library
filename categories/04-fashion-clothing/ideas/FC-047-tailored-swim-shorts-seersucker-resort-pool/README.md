# FC-047: The Navy Seersucker Tailored Swim Shorts Poolside

Category: Fashion and Clothing Advertisements
Subcategory: Menswear Swim & Resort
Concept ID: FC-047
Target Audience: Resort travelers and tailored menswear buyers aged 24–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing beside a sunlit limestone pool (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` cinches the brushed-nickel side-tab adjuster on tailored navy seersucker swim shorts (`@PRODUCT_REFERENCE`) cleanly flat before stepping toward the water.

## Creative Objective

Showcase tailored side-tab swim construction that looks sharp from pool to lunch.

## Why This Concept Works

Side-tab tailored swim shorts eliminate cheap drawstring bunching; showing the nickel cinch sells the upgrade.

## Visual Hook

Fingertips cinch a brushed-nickel side-tab adjuster on tailored navy seersucker swim shorts—zero elastic waistband bunching.

## Required References

- `@PERSON_REFERENCE`: Man (`@PERSON_REFERENCE`) wearing an unbuttoned crisp white linen shirt and tortoiseshell sunglasses.
- `@PRODUCT_REFERENCE`: Tailored navy-blue quick-dry Italian seersucker swim shorts (`@PRODUCT_REFERENCE`) with brushed-nickel side-tab waist adjusters and clean mid-thigh cut.
- `@LOCATION_REFERENCE`: Sunlit limestone resort pool edge (`@LOCATION_REFERENCE`) beside shimmering cobalt water.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Man (`@PERSON_REFERENCE`) wearing an unbuttoned crisp white linen shirt and tortoiseshell sunglasses)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit limestone resort pool edge (`@LOCATION_REFERENCE`) beside shimmering cobalt water)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tailored navy-blue quick-dry Italian seersucker swim shorts (`@PRODUCT_REFERENCE`) with brushed-nickel side-tab waist adjusters and clean mid-thigh cut)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` pulls the brushed-nickel side-tab adjuster on `@PRODUCT_REFERENCE` snugly flat.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides one hand casually into the angled pocket overlooking shimmering cobalt pool water.

## Main Production Prompt

### A. Video Objective
Showcase tailored side-tab swim construction that looks sharp from pool to lunch.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Man (`@PERSON_REFERENCE`) wearing an unbuttoned crisp white linen shirt and tortoiseshell sunglasses wearing/styling Tailored navy-blue quick-dry Italian seersucker swim shorts (`@PRODUCT_REFERENCE`) with brushed-nickel side-tab waist adjusters and clean mid-thigh cut.

### D. Environment, Physical Geography & Prop Continuity
Sunlit limestone resort pool edge (`@LOCATION_REFERENCE`) beside shimmering cobalt water. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at waist height, 24fps, crisp poolside bokeh.

### F. Lighting
Bright crisp coastal afternoon sun (5100K) grazing textured navy seersucker puckers and brushed nickel.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` pulls the brushed-nickel side-tab adjuster on `@PRODUCT_REFERENCE` snugly flat.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides one hand casually into the angled pocket overlooking shimmering cobalt pool water.

### H. Audio
Soft brushed-nickel buckle slide, gentle poolside water lap, and warm summer breeze. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid baggy neon boardshorts, thick bunched elastic waistband, extra tabs, or distorted hands.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/`, anchoring Scene 2 to `@PREVIOUS_SCENE_LAST_FRAME`.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate `@LOCATION_REFERENCE` using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as `@PREVIOUS_SCENE_LAST_FRAME`, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** `[CHARACTER/GARMENT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking garment drape, weave texture, and talent likeness before video generation prevents fabric morphing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Gimbal tracking or smooth motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/garment and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal lookbook variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form editorial fashion & luxury apparel commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

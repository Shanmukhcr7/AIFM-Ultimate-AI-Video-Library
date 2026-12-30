# FC-028: The Draped Bamboo-Modal Studio Wrap Top Morning Tie

Category: Fashion and Clothing Advertisements
Subcategory: Loungewear & Mindful Fashion
Concept ID: FC-028
Target Audience: Mindful-living & loungewear buyers aged 22–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing in warm morning window light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` wraps the soft elongated ties of a dusty-rose bamboo-modal ballet top (`@PRODUCT_REFERENCE`) smoothly around her waist and settles comfortably.

## Creative Objective

Sell buttery matte drape and effortless morning-to-studio comfort.

## Why This Concept Works

Ballet-wrap tying motions in warm morning light highlight waist fit and soft drape cleanly.

## Visual Hook

Fingertips wrap soft dusty-rose bamboo-modal ties smoothly around the waist in warm morning window sunbeams.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing matching wide-leg dusty-rose lounge trousers in soft morning light.
- `@PRODUCT_REFERENCE`: Ultra-soft draped dusty-rose organic bamboo-modal ballet wrap top (`@PRODUCT_REFERENCE`) with elongated waist ties and buttery matte finish.
- `@LOCATION_REFERENCE`: Warm sunlit plaster-and-linen bedroom dressing corner (`@LOCATION_REFERENCE`) with tall oak mirror edge.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing matching wide-leg dusty-rose lounge trousers in soft morning light)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit plaster-and-linen bedroom dressing corner (`@LOCATION_REFERENCE`) with tall oak mirror edge)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-soft draped dusty-rose organic bamboo-modal ballet wrap top (`@PRODUCT_REFERENCE`) with elongated waist ties and buttery matte finish)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm shot as `@PERSON_REFERENCE` crosses the front panels of `@PRODUCT_REFERENCE` smoothly across her torso.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` brings the soft dusty-rose ties forward and knots a gentle bow at the side waist.

## Main Production Prompt

### A. Video Objective
Sell buttery matte drape and effortless morning-to-studio comfort.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing matching wide-leg dusty-rose lounge trousers in soft morning light wearing/styling Ultra-soft draped dusty-rose organic bamboo-modal ballet wrap top (`@PRODUCT_REFERENCE`) with elongated waist ties and buttery matte finish.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit plaster-and-linen bedroom dressing corner (`@LOCATION_REFERENCE`) with tall oak mirror edge. Fixed spatial positions throughout.

### E. Cinematography
50mm portrait prime at waist-to-shoulder framing, 24fps.

### F. Lighting
Warm 4500K morning bedroom sunbeams diffused through sheer linen.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm shot as `@PERSON_REFERENCE` crosses the front panels of `@PRODUCT_REFERENCE` smoothly across her torso.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` brings the soft dusty-rose ties forward and knots a gentle bow at the side waist.

### H. Audio
Whisper-soft modal fabric brush and peaceful quiet morning bedroom ambiance. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny polyester sheen, tangled extra ribbons, crooked wrap neckline, or distorted fingers.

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

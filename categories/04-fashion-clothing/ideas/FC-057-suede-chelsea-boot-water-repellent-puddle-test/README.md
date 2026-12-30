# FC-057: The Hydrophobic Suede Boot Rain-Bead Street Test

Category: Fashion and Clothing Advertisements
Subcategory: Footwear Tech & Care
Concept ID: FC-057
Target Audience: Footwear buyers and autumn commuters aged 22–52
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Pausing on a rain-wet stone sidewalk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` steps calmly in hydrophobic espresso calf-suede boots (`@PRODUCT_REFERENCE`), showing crystal raindrops beading cleanly off the velvety suede vamp.

## Creative Objective

Overcome the #1 buyer objection to suede footwear: fear of rain damage.

## Why This Concept Works

Watching real raindrops bead cleanly off suede instantly converts skeptical buyers.

## Visual Hook

Raindrops hit rich espresso suede—and instead of soaking dark blotches, crystal beads roll cleanly off the velvety nap.

## Required References

- `@PERSON_REFERENCE`: Wearer's lower leg (`@PERSON_REFERENCE`) wearing tailored dark charcoal trousers.
- `@PRODUCT_REFERENCE`: Water-repellent treated espresso calf-suede derby boot (`@PRODUCT_REFERENCE`) with storm-welted commando rubber lug sole.
- `@LOCATION_REFERENCE`: Rain-wet city stone sidewalk (`@LOCATION_REFERENCE`) with fine afternoon rain droplets falling.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Wearer's lower leg (`@PERSON_REFERENCE`) wearing tailored dark charcoal trousers)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Rain-wet city stone sidewalk (`@LOCATION_REFERENCE`) with fine afternoon rain droplets falling)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Water-repellent treated espresso calf-suede derby boot (`@PRODUCT_REFERENCE`) with storm-welted commando rubber lug sole)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PRODUCT_REFERENCE` rests firmly on wet stone pavement while light rain droplets land on the espresso suede toe.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the wearer tilts the boot slightly forward, sending crystal water droplets rolling cleanly off the dry velvety suede.

## Main Production Prompt

### A. Video Objective
Overcome the #1 buyer objection to suede footwear: fear of rain damage.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Wearer's lower leg (`@PERSON_REFERENCE`) wearing tailored dark charcoal trousers wearing/styling Water-repellent treated espresso calf-suede derby boot (`@PRODUCT_REFERENCE`) with storm-welted commando rubber lug sole.

### D. Environment, Physical Geography & Prop Continuity
Rain-wet city stone sidewalk (`@LOCATION_REFERENCE`) with fine afternoon rain droplets falling. Fixed spatial positions throughout.

### E. Cinematography
85mm low sidewalk-level macro prime aimed at the toe vamp, 24fps.

### F. Lighting
Cool overcast rainy street light (6000K) making silver water beads pop against velvety espresso suede.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PRODUCT_REFERENCE` rests firmly on wet stone pavement while light rain droplets land on the espresso suede toe.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the wearer tilts the boot slightly forward, sending crystal water droplets rolling cleanly off the dry velvety suede.

### H. Audio
Gentle steady rain patter on stone pavement and crisp lug-sole tap. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid dark soaked wet suede stains, plastic glossy rubber boots, extra eyelets, or distorted ankles.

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

# FC-061: The Unfused Ivy Oxford Button-Down Collar Roll

Category: Fashion and Clothing Advertisements
Subcategory: Heritage Shirting & Menswear
Concept ID: FC-061
Target Audience: Ivy menswear collectors and smart-casual buyers aged 22–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing in a sunlit wood-paneled study (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` fastens the tiny collar-tip buttons of a university-stripe Oxford cloth shirt (`@PRODUCT_REFERENCE`) beneath a navy blazer, showcasing its soft natural S-curve collar roll.

## Creative Objective

Teach and showcase the coveted unfused S-curve OCBD collar roll.

## Why This Concept Works

Menswear enthusiasts obsess over soft unfused collar roll; a tight 8-second macro hits that exact nerve.

## Visual Hook

Macro close-up of fingertips unbuttoning the top neck button—letting an unfused Oxford cloth collar settle into its signature S-curve roll.

## Required References

- `@PERSON_REFERENCE`: Man (`@PERSON_REFERENCE`) wearing a tailored navy unstructured blazer.
- `@PRODUCT_REFERENCE`: Heavyweight university-stripe blue-and-white organic cotton Oxford cloth button-down shirt (`@PRODUCT_REFERENCE`) with classic unfused soft S-curve collar roll.
- `@LOCATION_REFERENCE`: Sunlit wood-paneled library study (`@LOCATION_REFERENCE`) bathed in warm morning window light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Man (`@PERSON_REFERENCE`) wearing a tailored navy unstructured blazer)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit wood-paneled library study (`@LOCATION_REFERENCE`) bathed in warm morning window light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavyweight university-stripe blue-and-white organic cotton Oxford cloth button-down shirt (`@PRODUCT_REFERENCE`) with classic unfused soft S-curve collar roll)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` fastens the small left collar-point button on `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smooths the navy blazer lapel lightly, leaving the soft natural S-curve collar roll framing the neck cleanly.

## Main Production Prompt

### A. Video Objective
Teach and showcase the coveted unfused S-curve OCBD collar roll.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Man (`@PERSON_REFERENCE`) wearing a tailored navy unstructured blazer wearing/styling Heavyweight university-stripe blue-and-white organic cotton Oxford cloth button-down shirt (`@PRODUCT_REFERENCE`) with classic unfused soft S-curve collar roll.

### D. Environment, Physical Geography & Prop Continuity
Sunlit wood-paneled library study (`@LOCATION_REFERENCE`) bathed in warm morning window light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at collar height, 24fps.

### F. Lighting
Warm crisp morning library window light (4800K) sculpting the soft S-curve collar shadow.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` fastens the small left collar-point button on `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smooths the navy blazer lapel lightly, leaving the soft natural S-curve collar roll framing the neck cleanly.

### H. Audio
Crisp heavyweight basketweave Oxford cotton brush and quiet sunlit study stillness. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid stiff flat fused dress collar, wavy flickering stripes, extra buttons, or distorted fingers.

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
- **Duration:** 8 seconds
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

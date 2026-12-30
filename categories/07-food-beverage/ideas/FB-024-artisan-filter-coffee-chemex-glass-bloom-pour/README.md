# FB-024: The Chemex Pour-Over Coffee Golden Bloom & Swirl

Category: Food and Beverage Commercials
Subcategory: Specialty Coffee Rituals
Concept ID: FB-024
Target Audience: Home brewers and coffee purists aged 22–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit oak counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts the wet paper filter cone off an hourglass glass Chemex (`@PRODUCT_REFERENCE`) and swirls the glowing ruby-amber brewed coffee gently in morning sunbeams.

## Creative Objective

Show pour-over clarity, clean glass craft, and calm morning coffee ritual.

## Why This Concept Works

Sunbeams glowing through swirled ruby-amber filter coffee in an hourglass Chemex look iconic.

## Visual Hook

Morning sunbeams glow through an hourglass glass carafe as fresh amber coffee drips rhythmically into crystal clarity.

## Required References

- `@PERSON_REFERENCE`: Brewer's hand (`@PERSON_REFERENCE`) wearing a clean oatmeal knit cuff.
- `@PRODUCT_REFERENCE`: Iconic hourglass borosilicate Chemex glass carafe (`@PRODUCT_REFERENCE`) with wooden collar & rawhide tie catching rich amber brewed coffee dripping cleanly through unbleached paper.
- `@LOCATION_REFERENCE`: Sunlit Scandinavian oak kitchen counter (`@LOCATION_REFERENCE`) in warm morning rays.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Brewer's hand (`@PERSON_REFERENCE`) wearing a clean oatmeal knit cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Scandinavian oak kitchen counter (`@LOCATION_REFERENCE`) in warm morning rays)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Iconic hourglass borosilicate Chemex glass carafe (`@PRODUCT_REFERENCE`) with wooden collar & rawhide tie catching rich amber brewed coffee dripping cleanly through unbleached paper)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of rich ruby-amber coffee dripping steadily into the lower bulb of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` grips the wooden collar smoothly and swirls the luminous ruby-amber brew gently.

## Main Production Prompt

### A. Video Objective
Show pour-over clarity, clean glass craft, and calm morning coffee ritual.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Brewer's hand (`@PERSON_REFERENCE`) wearing a clean oatmeal knit cuff preparing/serving Iconic hourglass borosilicate Chemex glass carafe (`@PRODUCT_REFERENCE`) with wooden collar & rawhide tie catching rich amber brewed coffee dripping cleanly through unbleached paper.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Scandinavian oak kitchen counter (`@LOCATION_REFERENCE`) in warm morning rays. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at carafe belly height, 24fps.

### F. Lighting
Warm 4500K morning window sunbeams backlighting ruby-amber coffee inside clear glass.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of rich ruby-amber coffee dripping steadily into the lower bulb of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` grips the wooden collar smoothly and swirls the luminous ruby-amber brew gently.

### H. Audio
Gentle rhythmic coffee drip-drip-drip, soft glass swirl, and peaceful morning kitchen stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid murky muddy black sludge, overflowing paper filter, garbled glass text, or distorted fingers.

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

- **Formula:** `[CHARACTER/DISH SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking appetizing food texture, crust/liquid viscosity, and tableware geometry before video generation prevents morphing artifacts.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked macro tripod or smooth tabletop slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the food/character and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal menu variations for instant visual consistency.
- Add menu typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form culinary ASMR & specialty food commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

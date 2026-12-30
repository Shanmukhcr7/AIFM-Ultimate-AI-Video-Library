# BS-086: The Rice-Enzyme Cleansing Powder Water-Activate

Category: Beauty and Skincare Advertisements
Subcategory: Gentle Exfoliation & K-Beauty
Concept ID: BS-086
Target Audience: Ingredient-conscious skincare buyers aged 20–48
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Over a sunlit ceramic basin (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` shakes a quarter-sized mound of fine rice-enzyme cleansing powder (`@PRODUCT_REFERENCE`) into her palm, adds three water drops, and works it into cushiony cloud micro-foam.

## Creative Objective

Show travel-friendly waterless powder freshness and gentle enzymatic micro-foam.

## Why This Concept Works

Powder-to-cloud-foam transformations are endlessly watchable on skincare feeds.

## Visual Hook

Fine snow-white rice-enzyme powder meets three drops of warm water in the palm—whipping instantly into cloud-soft micro-foam.

## Required References

- `@PERSON_REFERENCE`: Hands (`@PERSON_REFERENCE`) over a sunlit white ceramic basin.
- `@PRODUCT_REFERENCE`: Fine snow-white Japanese rice-bran & papaya enzyme cleansing powder (`@PRODUCT_REFERENCE`) transforming immediately with three drops of water into cushiony micro-foam.
- `@LOCATION_REFERENCE`: Sunlit minimalist bathroom ceramic basin (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hands (`@PERSON_REFERENCE`) over a sunlit white ceramic basin)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist bathroom ceramic basin (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Fine snow-white Japanese rice-bran & papaya enzyme cleansing powder (`@PRODUCT_REFERENCE`) transforming immediately with three drops of water into cushiony micro-foam)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up showing fine snow-white rice-enzyme powder (`@PRODUCT_REFERENCE`) resting in `@PERSON_REFERENCE`'s dry palm.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, clear water drops hit the powder as gentle palm circles whip it into cushiony snow-white micro-foam.

## Main Production Prompt

### A. Video Objective
Show travel-friendly waterless powder freshness and gentle enzymatic micro-foam.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Hands (`@PERSON_REFERENCE`) over a sunlit white ceramic basin applying/demonstrating Fine snow-white Japanese rice-bran & papaya enzyme cleansing powder (`@PRODUCT_REFERENCE`) transforming immediately with three drops of water into cushiony micro-foam.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist bathroom ceramic basin (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked tightly over the open palm, 24fps.

### F. Lighting
Bright clean morning window light (5100K) illuminating fine white powder turning into silky foam.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up showing fine snow-white rice-enzyme powder (`@PRODUCT_REFERENCE`) resting in `@PERSON_REFERENCE`'s dry palm.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, clear water drops hit the powder as gentle palm circles whip it into cushiony snow-white micro-foam.

### H. Audio
Soft delicate water droplet splash, silky foaming palm rub, and quiet morning stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid gritty coarse sand paste, giant overflowing dish-soap bubbles, garbled bottle labels, or distorted fingers.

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

- **Formula:** `[CHARACTER/PRODUCT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking natural skin texture, pore detail, and packaging geometry before video generation prevents plastic skin smoothing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 8 seconds
- **Camera Motion:** Locked macro tripod or smooth precision slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/product and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form clean-beauty & skincare commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

# FB-068: The Triple-Layer Iced Strawberry Matcha Glass Pour

Category: Food and Beverage Commercials
Subcategory: Specialty Coffee & Tea
Concept ID: FB-068
Target Audience: Gen-Z café culture and specialty drink buyers aged 16–35
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a bright white terrazzo counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours emerald ceremonial matcha slowly over iced milk and ruby strawberry puree inside `@PRODUCT_REFERENCE`.

## Creative Objective

Show clean ruby-ivory-jade tri-layer color separation.

## Why This Concept Works

Strawberry matcha tri-layer pours remain one of the most saved café Reels.

## Visual Hook

Vibrant jade ceremonial matcha floats gently over creamy milk and ruby strawberry puree—forming a crisp tri-color café jewel.

## Required References

- `@PERSON_REFERENCE`: Barista's hand (`@PERSON_REFERENCE`) pouring ceremonial matcha from a glass pitcher.
- `@PRODUCT_REFERENCE`: Clear ribbed glass (`@PRODUCT_REFERENCE`) layered with ruby macerated strawberry puree, crystal ice, creamy milk, and vibrant jade matcha crown.
- `@LOCATION_REFERENCE`: Bright sunlit white terrazzo café counter (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Barista's hand (`@PERSON_REFERENCE`) pouring ceremonial matcha from a glass pitcher)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright sunlit white terrazzo café counter (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clear ribbed glass (`@PRODUCT_REFERENCE`) layered with ruby macerated strawberry puree, crystal ice, creamy milk, and vibrant jade matcha crown)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of ruby strawberry puree and crystal ice under creamy white milk in `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours jade matcha over the top ice cube, forming a crisp green crown.

## Main Production Prompt

### A. Video Objective
Show clean ruby-ivory-jade tri-layer color separation.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Barista's hand (`@PERSON_REFERENCE`) pouring ceremonial matcha from a glass pitcher preparing/serving Clear ribbed glass (`@PRODUCT_REFERENCE`) layered with ruby macerated strawberry puree, crystal ice, creamy milk, and vibrant jade matcha crown.

### D. Environment, Physical Geography & Prop Continuity
Bright sunlit white terrazzo café counter (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at glass center height, 24fps.

### F. Lighting
Crisp 5000K daylight illuminating glowing ruby fruit base, white milk, and jade matcha.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of ruby strawberry puree and crystal ice under creamy white milk in `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours jade matcha over the top ice cube, forming a crisp green crown.

### H. Audio
Gentle ice clink and smooth pour stream in quiet bright café air. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid muddy brown mixed soup, artificial pink syrup, plastic cups, or distorted fingers.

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

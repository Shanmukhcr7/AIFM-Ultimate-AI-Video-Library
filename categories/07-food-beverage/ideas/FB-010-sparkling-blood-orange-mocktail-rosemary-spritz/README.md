# FB-010: The Blood-Orange & Rosemary Botanical Spritz

Category: Food and Beverage Commercials
Subcategory: Craft Mocktails & Refreshers
Concept ID: FB-010
Target Audience: Zero-proof drinkers and summer hospitality buyers aged 21–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit rooftop bar (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours chilled ruby blood-orange botanical aperitivo smoothly into sparkling tonic over crystal ice (`@PRODUCT_REFERENCE`) and tucks in a fresh fragrant rosemary sprig.

## Creative Objective

Sell zero-proof botanical sophistication with jewel-like golden-hour color.

## Why This Concept Works

Ruby blood-orange cascading into clear sparkling tonic in sunset light looks immediately refreshing.

## Visual Hook

Deep ruby blood-orange aperitivo cascades through sparkling crystal ice—turning a chilled spritz into glowing sunset crimson.

## Required References

- `@PERSON_REFERENCE`: Bartender's hand (`@PERSON_REFERENCE`) wearing a clean rolled white shirt sleeve.
- `@PRODUCT_REFERENCE`: Chilled stemmed crystal spritz glass (`@PRODUCT_REFERENCE`) holding clear sparkling tonic over crystal ice, topped with deep ruby-red blood-orange aperitivo and fresh rosemary sprig.
- `@LOCATION_REFERENCE`: Sunlit limestone rooftop patio bar (`@LOCATION_REFERENCE`) at golden hour.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Bartender's hand (`@PERSON_REFERENCE`) wearing a clean rolled white shirt sleeve)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit limestone rooftop patio bar (`@LOCATION_REFERENCE`) at golden hour)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Chilled stemmed crystal spritz glass (`@PRODUCT_REFERENCE`) holding clear sparkling tonic over crystal ice, topped with deep ruby-red blood-orange aperitivo and fresh rosemary sprig)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as deep ruby blood-orange liquid pours smoothly over crystal ice inside `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, sparkling bubbles dance upward as `@PERSON_REFERENCE` tucks a fresh green rosemary sprig neatly beside a blood-orange wheel.

## Main Production Prompt

### A. Video Objective
Sell zero-proof botanical sophistication with jewel-like golden-hour color.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Bartender's hand (`@PERSON_REFERENCE`) wearing a clean rolled white shirt sleeve preparing/serving Chilled stemmed crystal spritz glass (`@PRODUCT_REFERENCE`) holding clear sparkling tonic over crystal ice, topped with deep ruby-red blood-orange aperitivo and fresh rosemary sprig.

### D. Environment, Physical Geography & Prop Continuity
Sunlit limestone rooftop patio bar (`@LOCATION_REFERENCE`) at golden hour. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked at glass bowl height, 24fps.

### F. Lighting
Warm 4100K golden-hour sunset backlighting ruby liquid and sparkling fizz.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as deep ruby blood-orange liquid pours smoothly over crystal ice inside `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, sparkling bubbles dance upward as `@PERSON_REFERENCE` tucks a fresh green rosemary sprig neatly beside a blood-orange wheel.

### H. Audio
Crisp sparkling fizz effervescence, crystal ice clink, and gentle evening rooftop breeze. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid plastic party cups, cloudy murky slush, garbled bottle labels, or distorted fingers.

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

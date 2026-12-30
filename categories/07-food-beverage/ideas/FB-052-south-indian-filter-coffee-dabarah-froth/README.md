# FB-052: The Brass Dabarah South Indian Filter Coffee Froth

Category: Food and Beverage Commercials
Subcategory: Specialty Coffee & Tea
Concept ID: FB-052
Target Audience: Coffee connoisseurs and regional café buyers aged 20–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit teak veranda (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pulls steaming South Indian filter coffee cleanly between brass tumbler and dabarah (`@PRODUCT_REFERENCE`).

## Creative Objective

Showcase the signature aeration pour and thick golden foam cap.

## Why This Concept Works

The brass tumbler-to-dabarah aeration arc is an iconic kinetic coffee ritual.

## Visual Hook

A glistening arc of hot filter coffee drops between brass vessels—whipping up a velvety golden-ivory crown of foam.

## Required References

- `@PERSON_REFERENCE`: Host's hands (`@PERSON_REFERENCE`) with natural skin texture holding polished brass tumbler.
- `@PRODUCT_REFERENCE`: Traditional polished brass tumbler and dabarah (`@PRODUCT_REFERENCE`) overflowing with thick creamy micro-foam filter coffee.
- `@LOCATION_REFERENCE`: Warm teakwood morning veranda table (`@LOCATION_REFERENCE`) dappled with sunlight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Host's hands (`@PERSON_REFERENCE`) with natural skin texture holding polished brass tumbler)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm teakwood morning veranda table (`@LOCATION_REFERENCE`) dappled with sunlight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Traditional polished brass tumbler and dabarah (`@PRODUCT_REFERENCE`) overflowing with thick creamy micro-foam filter coffee)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 50mm view of steaming brass dabarah (`@PRODUCT_REFERENCE`) resting on sunlit teak.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the brass tumbler and pours a tall creamy ribbon back into the dabarah, building rich micro-foam.

## Main Production Prompt

### A. Video Objective
Showcase the signature aeration pour and thick golden foam cap.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Host's hands (`@PERSON_REFERENCE`) with natural skin texture holding polished brass tumbler preparing/serving Traditional polished brass tumbler and dabarah (`@PRODUCT_REFERENCE`) overflowing with thick creamy micro-foam filter coffee.

### D. Environment, Physical Geography & Prop Continuity
Warm teakwood morning veranda table (`@LOCATION_REFERENCE`) dappled with sunlight. Fixed spatial positions throughout.

### E. Cinematography
50mm prime at table height with gentle vertical tracking, 24fps.

### F. Lighting
Crisp 4600K morning veranda sunbeams grazing polished brass and creamy froth.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 50mm view of steaming brass dabarah (`@PRODUCT_REFERENCE`) resting on sunlit teak.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the brass tumbler and pours a tall creamy ribbon back into the dabarah, building rich micro-foam.

### H. Audio
Rhythmic frothy coffee pour and delicate brass resonance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid stainless steel travel mugs, spilled coffee splashes, garbled wall signs, or distorted fingers.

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

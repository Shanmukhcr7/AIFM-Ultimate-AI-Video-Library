# BS-100: The Bare-Skin Glass-Glow Morning Window Portrait

Category: Beauty and Skincare Advertisements
Subcategory: Brand Anthem & Radiance Finale
Concept ID: BS-100
Target Audience: Global skincare & clean-beauty audiences aged 18–60
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Closing Category 06 in luminous morning sunlight (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` finishes pressing her final drop of hydrating serum cleanly into her cheeks, turns calmly toward the sunlit window beside her frosted-glass ritual (`@PRODUCT_REFERENCE`), and smiles naturally.

## Creative Objective

Unite clean-beauty honesty, realistic skin texture, and calm morning self-care into an uplifting brand finale.

## Why This Concept Works

Ending on an unretouched, genuinely radiant sunlit face builds deeper emotional connection than any product packshot.

## Visual Hook

Pure, unfiltered morning sunlight dancing across healthy hydrated skin—celebrating real pores, calm confidence, and effortless ritual.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) with luminous hydrated bare skin, natural freckles/pores, and effortless smile wearing a crisp ivory linen robe.
- `@PRODUCT_REFERENCE`: Minimalist frosted-glass serum & barrier cream ritual (`@PRODUCT_REFERENCE`) resting softly on a sunlit travertine ledge beside serene morning skin.
- `@LOCATION_REFERENCE`: Sunlit minimalist Mediterranean limestone bathroom window (`@LOCATION_REFERENCE`) overlooking calm morning garden light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) with luminous hydrated bare skin, natural freckles/pores, and effortless smile wearing a crisp ivory linen robe)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist Mediterranean limestone bathroom window (`@LOCATION_REFERENCE`) overlooking calm morning garden light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist frosted-glass serum & barrier cream ritual (`@PRODUCT_REFERENCE`) resting softly on a sunlit travertine ledge beside serene morning skin)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 85mm portrait shot as `@PERSON_REFERENCE` gently presses her palms across her cheekbones, locking in calm morning hydration.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers her hands cleanly and turns gracefully toward the warm morning window with serene, radiant confidence.

## Main Production Prompt

### A. Video Objective
Unite clean-beauty honesty, realistic skin texture, and calm morning self-care into an uplifting brand finale.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) with luminous hydrated bare skin, natural freckles/pores, and effortless smile wearing a crisp ivory linen robe applying/demonstrating Minimalist frosted-glass serum & barrier cream ritual (`@PRODUCT_REFERENCE`) resting softly on a sunlit travertine ledge beside serene morning skin.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist Mediterranean limestone bathroom window (`@LOCATION_REFERENCE`) overlooking calm morning garden light. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait cinema prime on ultra-smooth slow push-in toward sunlit skin, 24fps.

### F. Lighting
Warm 4700K golden morning window sunbeams wrapping softly across natural skin pores and frosted glass.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 85mm portrait shot as `@PERSON_REFERENCE` gently presses her palms across her cheekbones, locking in calm morning hydration.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers her hands cleanly and turns gracefully toward the warm morning window with serene, radiant confidence.

### H. Audio
Soft serene morning birdsong outside the open window and peaceful quiet bathroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid plastic airbrushed skin smoothing, heavy full-glam foundation mask, garbled bottle labels, or distorted face.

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
- **Duration:** 15 seconds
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

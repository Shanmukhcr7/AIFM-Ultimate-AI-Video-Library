# BS-050: The Minimalist Frosted-Glass Skincare Shelfie Sunrise

Category: Beauty and Skincare Advertisements
Subcategory: Brand Collection & Lineup
Concept ID: BS-050
Target Audience: Skincare minimalists and clean-beauty brand fans aged 18–50
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Aligned neatly along a sunlit travertine bathroom ledge (`@LOCATION_REFERENCE`), a cohesive four-piece frosted-glass skincare lineup (`@PRODUCT_REFERENCE`) bathes in slow moving morning leaf shadows.

## Creative Objective

Present a calm, simplified 4-step daily routine replacing cluttered 12-step cabinets.

## Why This Concept Works

Sunlit dappled leaf shadows across cohesive frosted glass bottles define modern clean-beauty branding.

## Visual Hook

Warm morning leaf shadows dance calmly across a cohesive four-step frosted-glass skincare lineup on pale travertine.

## Required References

- `@PRODUCT_REFERENCE`: Cohesive four-piece minimalist frosted-glass & brushed-aluminum skincare collection (`@PRODUCT_REFERENCE`: cleanser, toner, serum dropper, barrier cream jar) arranged cleanly on travertine.
- `@LOCATION_REFERENCE`: Sunlit minimalist travertine bathroom ledge (`@LOCATION_REFERENCE`) with warm morning leaf shadows swaying gently.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/texture-focused beauty commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist travertine bathroom ledge (`@LOCATION_REFERENCE`) with warm morning leaf shadows swaying gently)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Cohesive four-piece minimalist frosted-glass & brushed-aluminum skincare collection (`@PRODUCT_REFERENCE`: cleanser, toner, serum dropper, barrier cream jar) arranged cleanly on travertine)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm lateral slider glide past the frosted cleanser and toner bottles of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles calmly framing all four vessels glowing softly in dappled morning leaf light.

## Main Production Prompt

### A. Video Objective
Present a calm, simplified 4-step daily routine replacing cluttered 12-step cabinets.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Cohesive four-piece minimalist frosted-glass & brushed-aluminum skincare collection (`@PRODUCT_REFERENCE`: cleanser, toner, serum dropper, barrier cream jar) arranged cleanly on travertine.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist travertine bathroom ledge (`@LOCATION_REFERENCE`) with warm morning leaf shadows swaying gently. Fixed spatial positions throughout.

### E. Cinematography
50mm slow tripod slider gliding smoothly past the four frosted vessels, 24fps.

### F. Lighting
Warm 4700K morning sunbeams casting gentle swaying botanical leaf shadows across frosted glass.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm lateral slider glide past the frosted cleanser and toner bottles of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles calmly framing all four vessels glowing softly in dappled morning leaf light.

### H. Audio
Peaceful quiet morning bathroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cluttered mismatched plastic drugstore bottles, garbled unreadable label paragraphs, or flickering light.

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
- **Duration:** 10 seconds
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

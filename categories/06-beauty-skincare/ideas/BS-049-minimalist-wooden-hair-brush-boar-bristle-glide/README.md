# BS-049: The Olivewood & Boar-Bristle Detangling Glide

Category: Beauty and Skincare Advertisements
Subcategory: Artisanal Hair Tools
Concept ID: BS-049
Target Audience: Hair-health & slow-beauty buyers aged 22–55
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing in warm morning light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` draws an oiled Italian olivewood boar-bristle brush (`@PRODUCT_REFERENCE`) slowly downward through glossy honey-brown hair from mid-length to ends.

## Creative Objective

Show static-free natural sebum distribution and heirloom wooden brush craft.

## Why This Concept Works

Slow satisfying hair-brushing strokes in warm backlight radiate calm self-care.

## Visual Hook

Warm morning light catches glossy honey-brown hair gliding smoothly beneath an oiled Italian olivewood boar-bristle brush.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) seen from three-quarter back wearing a soft cream linen shirt.
- `@PRODUCT_REFERENCE`: Hand-oiled Italian olivewood paddle hairbrush (`@PRODUCT_REFERENCE`) with natural boar-and-nylon cushion bristles.
- `@LOCATION_REFERENCE`: Sunlit minimalist bedroom dressing mirror (`@LOCATION_REFERENCE`) in warm morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) seen from three-quarter back wearing a soft cream linen shirt)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist bedroom dressing mirror (`@LOCATION_REFERENCE`) in warm morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-oiled Italian olivewood paddle hairbrush (`@PRODUCT_REFERENCE`) with natural boar-and-nylon cushion bristles)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Clean 50mm rear-three-quarter shot as `@PERSON_REFERENCE` settles `@PRODUCT_REFERENCE` gently at mid-length.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` draws `@PRODUCT_REFERENCE` smoothly downward through the ends, leaving mirror-smooth shine.

## Main Production Prompt

### A. Video Objective
Show static-free natural sebum distribution and heirloom wooden brush craft.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) seen from three-quarter back wearing a soft cream linen shirt applying/demonstrating Hand-oiled Italian olivewood paddle hairbrush (`@PRODUCT_REFERENCE`) with natural boar-and-nylon cushion bristles.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist bedroom dressing mirror (`@LOCATION_REFERENCE`) in warm morning light. Fixed spatial positions throughout.

### E. Cinematography
50mm portrait prime at shoulder height, 24fps.

### F. Lighting
Warm 4700K morning window backlight illuminating glossy brushed hair strands.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Clean 50mm rear-three-quarter shot as `@PERSON_REFERENCE` settles `@PRODUCT_REFERENCE` gently at mid-length.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` draws `@PRODUCT_REFERENCE` smoothly downward through the ends, leaving mirror-smooth shine.

### H. Audio
Crisp soft natural bristle-through-hair brush whisper and quiet morning bedroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cheap neon plastic paddle brush, tangled frizzy knots, extra brushes, or distorted hands.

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

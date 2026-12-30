# BS-052: The Warm Terracotta Cream Bronzer Temple Sweep

Category: Beauty and Skincare Advertisements
Subcategory: Sun-Kissed Complexion
Concept ID: BS-052
Target Audience: Clean-makeup buyers aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Facing warm afternoon window light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` buffs warm matte terracotta cream bronzer (`@PRODUCT_REFERENCE`) smoothly across her upper temple and cheekbone using a soft angled brush.

## Creative Objective

Show natural matte sun-kissed warmth without orange streaks or chalky glitter.

## Why This Concept Works

Soft cream bronzer blending in natural afternoon sun sells effortless summer warmth year-round.

## Visual Hook

Two fluffy brush sweeps melt creamy terracotta bronzer seamlessly across sunlit temples—instant vacation warmth with zero shimmer fallout.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) with natural skin pores and sun-warmed complexion.
- `@PRODUCT_REFERENCE`: Silky warm-terracotta cream-to-powder bronzer (`@PRODUCT_REFERENCE`) swept softly across the upper temple and cheekbone with a fluffy angled brush.
- `@LOCATION_REFERENCE`: Sunlit minimalist vanity window (`@LOCATION_REFERENCE`) in warm afternoon rays.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) with natural skin pores and sun-warmed complexion)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist vanity window (`@LOCATION_REFERENCE`) in warm afternoon rays)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Silky warm-terracotta cream-to-powder bronzer (`@PRODUCT_REFERENCE`) swept softly across the upper temple and cheekbone with a fluffy angled brush)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` touches the soft bronzer-loaded angled brush (`@PRODUCT_REFERENCE`) lightly to her temple.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, two gentle sweeping arcs diffuse the terracotta cream smoothly into natural sun-kissed warmth.

## Main Production Prompt

### A. Video Objective
Show natural matte sun-kissed warmth without orange streaks or chalky glitter.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) with natural skin pores and sun-warmed complexion applying/demonstrating Silky warm-terracotta cream-to-powder bronzer (`@PRODUCT_REFERENCE`) swept softly across the upper temple and cheekbone with a fluffy angled brush.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist vanity window (`@LOCATION_REFERENCE`) in warm afternoon rays. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro at temple-and-cheek height, 24fps.

### F. Lighting
Warm 4400K afternoon sunbeams highlighting natural blended warmth.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` touches the soft bronzer-loaded angled brush (`@PRODUCT_REFERENCE`) lightly to her temple.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, two gentle sweeping arcs diffuse the terracotta cream smoothly into natural sun-kissed warmth.

### H. Audio
Soft plush synthetic brush sweep on skin and quiet afternoon room tone. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh muddy orange stripes, chunky gold bronzer glitter, extra brushes, or blurred skin filter.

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

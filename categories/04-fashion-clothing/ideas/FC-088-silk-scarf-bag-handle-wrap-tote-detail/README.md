# FC-088: The Silk Twilly Ribbon Handle Wrap Handbag Detail

Category: Fashion and Clothing Advertisements
Subcategory: Luxury Accessories & Styling
Concept ID: FC-088
Target Audience: Luxury handbag owners and accessory shoppers aged 22–52
Recommended Platform: Instagram Reels / TikTok / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit marble dressing vanity (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` wraps the final spiral of an ivory-and-cobalt silk twilly ribbon (`@PRODUCT_REFERENCE`) cleanly around a structured tan leather bag handle and knots a neat bow.

## Creative Objective

Show effortless handle protection and colorful bespoke handbag personalization.

## Why This Concept Works

Twilly handle-wrapping tutorials consistently drive huge saves among luxury bag collectors.

## Visual Hook

Fingertips finish spiraling a vibrant ivory-and-cobalt silk twilly neatly around a tan leather bag handle and tie a crisp bow.

## Required References

- `@PERSON_REFERENCE`: Stylist's hands (`@PERSON_REFERENCE`) wearing a clean cream cashmere cuff.
- `@PRODUCT_REFERENCE`: Slender printed ivory-and-cobalt silk twill twilly ribbon (`@PRODUCT_REFERENCE`) spiraled neatly around the rolled tan leather top handle of a structured tote.
- `@LOCATION_REFERENCE`: Sunlit marble dressing vanity console (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Stylist's hands (`@PERSON_REFERENCE`) wearing a clean cream cashmere cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit marble dressing vanity console (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Slender printed ivory-and-cobalt silk twill twilly ribbon (`@PRODUCT_REFERENCE`) spiraled neatly around the rolled tan leather top handle of a structured tote)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` wraps `@PRODUCT_REFERENCE` smoothly around the final inch of the tan leather handle.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` ties one neat crisp silk bow at the base ring, leaving clean symmetrical ribbon tails.

## Main Production Prompt

### A. Video Objective
Show effortless handle protection and colorful bespoke handbag personalization.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Stylist's hands (`@PERSON_REFERENCE`) wearing a clean cream cashmere cuff wearing/styling Slender printed ivory-and-cobalt silk twill twilly ribbon (`@PRODUCT_REFERENCE`) spiraled neatly around the rolled tan leather top handle of a structured tote.

### D. Environment, Physical Geography & Prop Continuity
Sunlit marble dressing vanity console (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at tabletop height, 24fps.

### F. Lighting
Warm morning dressing-room sunlight (4800K) catching glossy silk twill and smooth tan leather.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` wraps `@PRODUCT_REFERENCE` smoothly around the final inch of the tan leather handle.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` ties one neat crisp silk bow at the base ring, leaving clean symmetrical ribbon tails.

### H. Audio
Delicate crisp silk twill rustle, soft leather handle tap, and quiet morning room tone. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid messy loose unraveling ribbon, garbled luxury brand logos, extra bag handles, or distorted fingers.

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
- **Duration:** 10 seconds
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

# FC-093: The Sage Linen-Wool Blazer & Tailored Short Set

Category: Fashion and Clothing Advertisements
Subcategory: Modern Womenswear & Suiting
Concept ID: FC-093
Target Audience: Creative professionals and warm-weather suit buyers aged 24–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking briskly down sunlit gallery steps (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` wears a relaxed pale-sage wool-linen blazer-and-Bermuda suit (`@PRODUCT_REFERENCE`), fastening one horn jacket button smoothly mid-stride.

## Creative Objective

Show breathable warm-weather tailoring set versatility.

## Why This Concept Works

Matching pastel-sage short-suits look fresh, modern, and office-ready in warm climates.

## Visual Hook

Effortless summer suiting—a relaxed pale-sage blazer and pleated Bermudas moving smoothly down sunlit gallery steps.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a clean white silk camisole and minimal leather mules.
- `@PRODUCT_REFERENCE`: Matching pale-sage breathable tropical wool-linen single-breasted relaxed blazer and tailored pleated Bermudas (`@PRODUCT_REFERENCE`).
- `@LOCATION_REFERENCE`: Sunlit limestone architectural gallery steps (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a clean white silk camisole and minimal leather mules)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit limestone architectural gallery steps (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matching pale-sage breathable tropical wool-linen single-breasted relaxed blazer and tailored pleated Bermudas (`@PRODUCT_REFERENCE`))
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` descends the stone gallery steps wearing `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides one hand effortlessly into her trouser pocket as the relaxed blazer tails sway softly.

## Main Production Prompt

### A. Video Objective
Show breathable warm-weather tailoring set versatility.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a clean white silk camisole and minimal leather mules wearing/styling Matching pale-sage breathable tropical wool-linen single-breasted relaxed blazer and tailored pleated Bermudas (`@PRODUCT_REFERENCE`).

### D. Environment, Physical Geography & Prop Continuity
Sunlit limestone architectural gallery steps (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking backward smoothly down the steps, 24fps.

### F. Lighting
Bright crisp morning sunlight (5100K) grazing pale-sage linen-wool texture.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` descends the stone gallery steps wearing `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides one hand effortlessly into her trouser pocket as the relaxed blazer tails sway softly.

### H. Audio
Soft airy linen-wool rustle, crisp leather mule taps on limestone, and quiet morning city air. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny stiff polyester suit, wrinkled crumpled shorts, extra lapels, or distorted hands.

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

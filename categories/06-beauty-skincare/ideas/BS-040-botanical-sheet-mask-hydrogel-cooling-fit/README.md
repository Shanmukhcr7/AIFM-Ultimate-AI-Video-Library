# BS-040: The Translucent Marine Hydrogel Sheet Mask Peel

Category: Beauty and Skincare Advertisements
Subcategory: Sheet Masks & Intensive Care
Concept ID: BS-040
Target Audience: K-beauty & pre-event glow buyers aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Relaxing in crisp morning bedroom light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` peels a translucent marine-collagen hydrogel mask (`@PRODUCT_REFERENCE`) smoothly upward from her jawline to reveal plump, luminous glass-skin glow.

## Creative Objective

Show dramatic plump hydrated reveal after hydrogel serum absorption.

## Why This Concept Works

Hydrogel mask peel-offs revealing dewy glass skin consistently go viral on beauty feeds.

## Visual Hook

Peeling back a translucent hydrogel mask reveals glass-like hydrated cheekbone radiance in crisp morning sun.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) with eyes calmly closed and hair neatly pinned back.
- `@PRODUCT_REFERENCE`: Crystal-clear translucent marine-collagen hydrogel facial mask (`@PRODUCT_REFERENCE`) turning softly transparent as serum absorbs into skin.
- `@LOCATION_REFERENCE`: Sunlit serene white-linen bedroom (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) with eyes calmly closed and hair neatly pinned back)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit serene white-linen bedroom (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crystal-clear translucent marine-collagen hydrogel facial mask (`@PRODUCT_REFERENCE`) turning softly transparent as serum absorbs into skin)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts the lower edge of the translucent hydrogel mask (`@PRODUCT_REFERENCE`) gently at her chin.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` peels `@PRODUCT_REFERENCE` smoothly upward, unveiling dewy plump luminous skin.

## Main Production Prompt

### A. Video Objective
Show dramatic plump hydrated reveal after hydrogel serum absorption.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) with eyes calmly closed and hair neatly pinned back applying/demonstrating Crystal-clear translucent marine-collagen hydrogel facial mask (`@PRODUCT_REFERENCE`) turning softly transparent as serum absorbs into skin.

### D. Environment, Physical Geography & Prop Continuity
Sunlit serene white-linen bedroom (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro at cheek height, 24fps.

### F. Lighting
Bright crisp morning window light (5100K) catching glossy hydrated cheekbone glow.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts the lower edge of the translucent hydrogel mask (`@PRODUCT_REFERENCE`) gently at her chin.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` peels `@PRODUCT_REFERENCE` smoothly upward, unveiling dewy plump luminous skin.

### H. Audio
Subtle soft moist hydrogel peel whisper and quiet serene morning room tone. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid tearing crumbly paper napkin, painful waxing tug, extra hands, or blurred plastic skin filter.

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

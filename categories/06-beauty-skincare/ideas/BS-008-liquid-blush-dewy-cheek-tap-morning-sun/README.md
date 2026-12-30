# BS-008: The Sheer Peach Serum-Blush Fingertip Tap

Category: Beauty and Skincare Advertisements
Subcategory: Color Cosmetics & Cheek
Concept ID: BS-008
Target Audience: Clean-girl makeup buyers aged 18–40
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Facing crisp morning daylight (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` taps two tiny dots of sheer peach serum-blush (`@PRODUCT_REFERENCE`) gently into her high cheekbone with her ring finger, leaving a natural flushed glow.

## Creative Objective

Show foolproof sheer blendability that lets natural skin and freckles shine through.

## Why This Concept Works

Fingertip serum-blush blending on unretouched freckled skin is the peak clean-makeup hook.

## Visual Hook

Two tiny dots of sheer peach serum-blush melt seamlessly into natural freckled skin with three gentle fingertip taps.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) with fresh natural freckled skin and brushed brows.
- `@PRODUCT_REFERENCE`: Dewy sheer peach serum-blush (`@PRODUCT_REFERENCE`) dotted lightly twice on the high cheekbone and tapped seamlessly into skin.
- `@LOCATION_REFERENCE`: Sunlit minimalist vanity mirror corner (`@LOCATION_REFERENCE`) in crisp morning daylight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) with fresh natural freckled skin and brushed brows)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist vanity mirror corner (`@LOCATION_REFERENCE`) in crisp morning daylight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Dewy sheer peach serum-blush (`@PRODUCT_REFERENCE`) dotted lightly twice on the high cheekbone and tapped seamlessly into skin)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up showing two small dewy peach dots of `@PRODUCT_REFERENCE` resting on `@PERSON_REFERENCE`'s cheekbone.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps gently with her ring finger, diffusing the peach tint seamlessly into a fresh sunlit flush.

## Main Production Prompt

### A. Video Objective
Show foolproof sheer blendability that lets natural skin and freckles shine through.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) with fresh natural freckled skin and brushed brows applying/demonstrating Dewy sheer peach serum-blush (`@PRODUCT_REFERENCE`) dotted lightly twice on the high cheekbone and tapped seamlessly into skin.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist vanity mirror corner (`@LOCATION_REFERENCE`) in crisp morning daylight. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro at cheek height, 24fps.

### F. Lighting
Bright soft morning window daylight (5100K) preserving natural freckles and dewy sheen.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up showing two small dewy peach dots of `@PRODUCT_REFERENCE` resting on `@PERSON_REFERENCE`'s cheekbone.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps gently with her ring finger, diffusing the peach tint seamlessly into a fresh sunlit flush.

### H. Audio
Subtle gentle fingertip-on-cheek tap and quiet morning room tone. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh clownish red streak, heavy cakey powder foundation, extra fingers, or blurred skin filter.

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

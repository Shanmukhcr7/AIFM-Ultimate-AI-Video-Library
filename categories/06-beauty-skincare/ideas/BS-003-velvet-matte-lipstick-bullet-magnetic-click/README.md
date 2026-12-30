# BS-003: The Sculpted Velvet-Crimson Lipstick Magnetic Snap

Category: Beauty and Skincare Advertisements
Subcategory: Color Cosmetics & Lip
Concept ID: BS-003
Target Audience: Makeup lovers and luxury beauty shoppers aged 18–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Above a dark-marble vanity (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` twists a faceted velvet-crimson lipstick bullet (`@PRODUCT_REFERENCE`) smoothly upward to catch studio rim light, then snaps its weighted magnetic cap cleanly shut.

## Creative Objective

Showcase velvety pigment texture and satisfying weighted magnetic case click.

## Why This Concept Works

Lipstick twist-up + magnetic cap click combines makeup lust with tactile hardware ASMR.

## Visual Hook

Macro close-up of a faceted velvety crimson lipstick bullet twisting smoothly upward—then snapping shut inside weighted magnetic brass.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) with manicured natural nails and tailored black blazer cuff.
- `@PRODUCT_REFERENCE`: Weighted brushed-brass & matte-black octagonal lipstick tube (`@PRODUCT_REFERENCE`) twisting up a velvety true-crimson bullet with crisp faceted tip.
- `@LOCATION_REFERENCE`: Minimalist honed dark-marble vanity table (`@LOCATION_REFERENCE`) in crisp studio light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) with manicured natural nails and tailored black blazer cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist honed dark-marble vanity table (`@LOCATION_REFERENCE`) in crisp studio light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Weighted brushed-brass & matte-black octagonal lipstick tube (`@PRODUCT_REFERENCE`) twisting up a velvety true-crimson bullet with crisp faceted tip)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` twists the brushed-brass base of `@PRODUCT_REFERENCE`, rising the faceted velvet-crimson bullet smoothly upward.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers the weighted matte-black cap cleanly over `@PRODUCT_REFERENCE`, clicking magnetically flush.

## Main Production Prompt

### A. Video Objective
Showcase velvety pigment texture and satisfying weighted magnetic case click.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) with manicured natural nails and tailored black blazer cuff applying/demonstrating Weighted brushed-brass & matte-black octagonal lipstick tube (`@PRODUCT_REFERENCE`) twisting up a velvety true-crimson bullet with crisp faceted tip.

### D. Environment, Physical Geography & Prop Continuity
Minimalist honed dark-marble vanity table (`@LOCATION_REFERENCE`) in crisp studio light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at vanity height, 24fps.

### F. Lighting
Crisp studio softbox key (5100K) + warm brass edge rim highlighting velvety crimson pigment.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` twists the brushed-brass base of `@PRODUCT_REFERENCE`, rising the faceted velvet-crimson bullet smoothly upward.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers the weighted matte-black cap cleanly over `@PRODUCT_REFERENCE`, clicking magnetically flush.

### H. Audio
Silky mechanical lipstick twist whisper followed by a crisp weighted magnetic cap click. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid melted smeared wax bullet, garbled tube engraving text, extra caps, or distorted fingers.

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

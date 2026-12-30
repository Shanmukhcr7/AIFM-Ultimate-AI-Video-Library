# FC-029: The Braided Calfskin Belt & Japanese Twill Chino Tuck

Category: Fashion and Clothing Advertisements
Subcategory: Smart-Casual Menswear
Concept ID: FC-029
Target Audience: Smart-casual professionals aged 24–52
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In a sunlit walnut dressing room (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` threads a hand-braided espresso calfskin belt (`@PRODUCT_REFERENCE`) through khaki Japanese-twill chinos and seats the brass prong cleanly through the woven leather.

## Creative Objective

Highlight infinite hole-free fit and artisanal braided leather craftsmanship.

## Why This Concept Works

Braided belts allow exact micro-adjustment anywhere—showing the brass prong slip straight into the weave sells it instantly.

## Visual Hook

Macro close-up of a solid brushed-brass belt prong sliding cleanly straight through hand-braided espresso leather weave.

## Required References

- `@PERSON_REFERENCE`: Man (`@PERSON_REFERENCE`) wearing a crisp light-blue Oxford button-down shirt.
- `@PRODUCT_REFERENCE`: Hand-braided espresso calfskin leather belt (`@PRODUCT_REFERENCE`) with solid brushed-brass prong buckle threaded through crisp khaki Japanese-twill chinos.
- `@LOCATION_REFERENCE`: Sunlit walnut wardrobe dressing room (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Man (`@PERSON_REFERENCE`) wearing a crisp light-blue Oxford button-down shirt)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit walnut wardrobe dressing room (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-braided espresso calfskin leather belt (`@PRODUCT_REFERENCE`) with solid brushed-brass prong buckle threaded through crisp khaki Japanese-twill chinos)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` slides the braided leather tip of `@PRODUCT_REFERENCE` smoothly through the brushed-brass frame.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` seats the brass prong cleanly between braided strands and tucks the belt tail through the khaki keeper.

## Main Production Prompt

### A. Video Objective
Highlight infinite hole-free fit and artisanal braided leather craftsmanship.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Man (`@PERSON_REFERENCE`) wearing a crisp light-blue Oxford button-down shirt wearing/styling Hand-braided espresso calfskin leather belt (`@PRODUCT_REFERENCE`) with solid brushed-brass prong buckle threaded through crisp khaki Japanese-twill chinos.

### D. Environment, Physical Geography & Prop Continuity
Sunlit walnut wardrobe dressing room (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at waist height, 24fps, crisp leather-weave focus.

### F. Lighting
Warm morning dressing-room window light (4800K) catching oiled espresso leather and brushed brass.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` slides the braided leather tip of `@PRODUCT_REFERENCE` smoothly through the brushed-brass frame.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` seats the brass prong cleanly between braided strands and tucks the belt tail through the khaki keeper.

### H. Audio
Crisp supple braided leather creak, subtle brass buckle clink, and soft cotton twill brush. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cheap stamped fake-braid plastic belt, crooked prong, extra belt loops, or distorted fingers.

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

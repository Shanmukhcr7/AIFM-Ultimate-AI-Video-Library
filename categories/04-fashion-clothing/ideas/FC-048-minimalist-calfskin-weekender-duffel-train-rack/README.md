# FC-048: The Pebble-Grain Espresso Leather Weekender Zip

Category: Fashion and Clothing Advertisements
Subcategory: Travel Carry & Leathercraft
Concept ID: FC-048
Target Audience: Weekend travelers and luxury menswear buyers aged 26–58
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Resting on a sunlit walnut hotel bench (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` draws the polished-brass zipper of an espresso pebble-grain leather weekender (`@PRODUCT_REFERENCE`) smoothly shut and lifts it effortlessly by its rolled handles.

## Creative Objective

Show supple pebble-leather grain, rolled handle comfort, and heirloom brass hardware.

## Why This Concept Works

Every frequent traveler appreciates a smooth brass zipper glide over supple pebble leather.

## Visual Hook

A heavy polished-brass zipper glides smoothly across supple pebble-grain espresso leather—closing a weekend bag cleanly.

## Required References

- `@PERSON_REFERENCE`: Traveler's hands (`@PERSON_REFERENCE`) wearing a clean navy wool blazer cuff.
- `@PRODUCT_REFERENCE`: Supple pebble-grain espresso calfskin weekender duffel bag (`@PRODUCT_REFERENCE`) with rolled leather handles and polished solid-brass Riri zipper.
- `@LOCATION_REFERENCE`: Warm sunlit walnut boutique hotel bed bench (`@LOCATION_REFERENCE`) beside crisp white linen.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler's hands (`@PERSON_REFERENCE`) wearing a clean navy wool blazer cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit walnut boutique hotel bed bench (`@LOCATION_REFERENCE`) beside crisp white linen)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Supple pebble-grain espresso calfskin weekender duffel bag (`@PRODUCT_REFERENCE`) with rolled leather handles and polished solid-brass Riri zipper)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` pulls the polished-brass zipper pull smoothly across the curved top of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gathers both rolled leather handles cleanly into one hand and lifts `@PRODUCT_REFERENCE` off the bench.

## Main Production Prompt

### A. Video Objective
Show supple pebble-leather grain, rolled handle comfort, and heirloom brass hardware.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Traveler's hands (`@PERSON_REFERENCE`) wearing a clean navy wool blazer cuff wearing/styling Supple pebble-grain espresso calfskin weekender duffel bag (`@PRODUCT_REFERENCE`) with rolled leather handles and polished solid-brass Riri zipper.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit walnut boutique hotel bed bench (`@LOCATION_REFERENCE`) beside crisp white linen. Fixed spatial positions throughout.

### E. Cinematography
50mm tabletop-height cinema lens pushing gently closer, 24fps.

### F. Lighting
Warm crisp morning hotel window sunlight (4800K) grazing pebbled espresso leather and polished brass.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` pulls the polished-brass zipper pull smoothly across the curved top of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gathers both rolled leather handles cleanly into one hand and lifts `@PRODUCT_REFERENCE` off the bench.

### H. Audio
Silky heavy brass zipper glide, supple leather handle creak, and quiet boutique hotel room tone. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid stiff plastic vinyl duffel, crooked broken zipper teeth, garbled luggage tags, or distorted fingers.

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

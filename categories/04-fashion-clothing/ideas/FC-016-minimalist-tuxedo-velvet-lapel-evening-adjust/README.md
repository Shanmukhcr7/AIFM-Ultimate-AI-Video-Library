# FC-016: The Midnight-Blue Barathea Tuxedo Cufflink Adjust

Category: Fashion and Clothing Advertisements
Subcategory: Formalwear & Menswear
Concept ID: FC-016
Target Audience: Grooms, black-tie attendees, and formalwear buyers aged 24–58
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a warm-lit walnut hotel suite (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` adjusts the satin-silk peak lapel of a midnight-navy dinner jacket (`@PRODUCT_REFERENCE`) and shoots his crisp French cuffs smoothly.

## Creative Objective

Showcase razor-sharp bespoke black-tie proportions and satin-vs-wool texture contrast.

## Why This Concept Works

Every groom and black-tie buyer knows the 'cuff shoot'—it signals tailored precision immediately.

## Visual Hook

In warm evening tungsten light, fingertips shoot a crisp white French cuff half an inch past a midnight-navy barathea sleeve.

## Required References

- `@PERSON_REFERENCE`: Gentleman (`@PERSON_REFERENCE`) wearing a crisp white pleated Marcella evening shirt.
- `@PRODUCT_REFERENCE`: Bespoke midnight-navy barathea wool dinner jacket (`@PRODUCT_REFERENCE`) with satin-silk peak lapels and subtle mother-of-pearl cufflinks.
- `@LOCATION_REFERENCE`: Moody warm-lit architectural walnut hotel suite dressing mirror (`@LOCATION_REFERENCE`) at evening.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Gentleman (`@PERSON_REFERENCE`) wearing a crisp white pleated Marcella evening shirt)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Moody warm-lit architectural walnut hotel suite dressing mirror (`@LOCATION_REFERENCE`) at evening)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Bespoke midnight-navy barathea wool dinner jacket (`@PRODUCT_REFERENCE`) with satin-silk peak lapels and subtle mother-of-pearl cufflinks)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` smooths the lustrous satin peak lapel of `@PRODUCT_REFERENCE` gently downward.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pulls his crisp white French cuff cleanly into view past the midnight sleeve hem.

## Main Production Prompt

### A. Video Objective
Showcase razor-sharp bespoke black-tie proportions and satin-vs-wool texture contrast.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Gentleman (`@PERSON_REFERENCE`) wearing a crisp white pleated Marcella evening shirt wearing/styling Bespoke midnight-navy barathea wool dinner jacket (`@PRODUCT_REFERENCE`) with satin-silk peak lapels and subtle mother-of-pearl cufflinks.

### D. Environment, Physical Geography & Prop Continuity
Moody warm-lit architectural walnut hotel suite dressing mirror (`@LOCATION_REFERENCE`) at evening. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait prime at lapel-and-cuff height, 24fps, warm shallow focus.

### F. Lighting
Warm 3200K evening sconce key light + cool twilight window rim tracing midnight wool shoulders.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` smooths the lustrous satin peak lapel of `@PRODUCT_REFERENCE` gently downward.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pulls his crisp white French cuff cleanly into view past the midnight sleeve hem.

### H. Audio
Crisp starched cotton cuff brush, soft fine wool sleeve rustle, and quiet evening hotel suite stillness. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny cheap polyester suit, crooked bow tie, extra cufflinks, or distorted hands.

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

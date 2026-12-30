# SE-015: The Brushed Titanium Smart Ring on Ceramic Espresso Cup

Category: Smartphone and Electronics Advertisements
Subcategory: Wearables & Health Tech
Concept ID: SE-015
Target Audience: Biohackers, runners, and minimalist wearable buyers aged 24–45
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit travertine cafe counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` wears a slim brushed-titanium smart ring (`@PRODUCT_REFERENCE`) while lifting a warm stoneware espresso cup, showcasing how invisible health tech blends into jewelry.

## Creative Objective

Position the smart ring as understated everyday jewelry rather than bulky fitness hardware.

## Why This Concept Works

Everyday tactile rituals like holding morning coffee make wearable comfort and weightlessness feel effortless and aspirational.

## Visual Hook

Tight macro of a brushed-titanium smart ring catching warm morning light as fingers lift a stoneware espresso cup.

## Required References

- `@PERSON_REFERENCE`: Minimalist creative (`@PERSON_REFERENCE`) wearing a tailored sand-colored cotton shirt sleeve.
- `@PRODUCT_REFERENCE`: Sleek brushed-titanium smart ring (`@PRODUCT_REFERENCE`) with subtle faceted top edge and dark inner sensor band.
- `@LOCATION_REFERENCE`: Warm travertine cafe counter (`@LOCATION_REFERENCE`) with a handmade stoneware espresso cup and morning sunbeam.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Minimalist creative (`@PERSON_REFERENCE`) wearing a tailored sand-colored cotton shirt sleeve)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm travertine cafe counter (`@LOCATION_REFERENCE`) with a handmade stoneware espresso cup and morning sunbeam)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek brushed-titanium smart ring (`@PRODUCT_REFERENCE`) with subtle faceted top edge and dark inner sensor band)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm macro tracking shot as `@PERSON_REFERENCE` reaches gently onto the stoneware cup handle, revealing `@PRODUCT_REFERENCE` catching crisp golden light on the index finger.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth subtle pull-back as `@PERSON_REFERENCE` lifts the cup slightly, keeping `@PRODUCT_REFERENCE` sharp against soft café background bokeh.

## Main Production Prompt

### A. Video Objective
Position the smart ring as understated everyday jewelry rather than bulky fitness hardware.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Minimalist creative (`@PERSON_REFERENCE`) wearing a tailored sand-colored cotton shirt sleeve interacting naturally with Sleek brushed-titanium smart ring (`@PRODUCT_REFERENCE`) with subtle faceted top edge and dark inner sensor band.

### D. Environment, Physical Geography & Prop Continuity
Warm travertine cafe counter (`@LOCATION_REFERENCE`) with a handmade stoneware espresso cup and morning sunbeam. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime lens at 24fps, ultra-shallow depth of field tracking the hand motion.

### F. Lighting
Golden morning window side-light (4500K) creating warm specular highlights on titanium facets and ceramic glaze.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm macro tracking shot as `@PERSON_REFERENCE` reaches gently onto the stoneware cup handle, revealing `@PRODUCT_REFERENCE` catching crisp golden light on the index finger.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth subtle pull-back as `@PERSON_REFERENCE` lifts the cup slightly, keeping `@PRODUCT_REFERENCE` sharp against soft café background bokeh.

### H. Audio
Soft ceramic saucer clink, quiet café room tone, and faint morning steam hush. No dialogue, no music.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid extra rings appearing, distorted finger anatomy, oversized bulky ring proportions, or flickering light.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\, anchoring Scene 2 to \@PREVIOUS_SCENE_LAST_FRAME\.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate \@LOCATION_REFERENCE\ using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as \@PREVIOUS_SCENE_LAST_FRAME\, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** \[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping \@PREVIOUS_SCENE_LAST_FRAME\ between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

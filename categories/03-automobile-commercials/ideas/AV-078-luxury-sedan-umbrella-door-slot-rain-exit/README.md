# AV-078: The Concealed Door-Frame Umbrella Rainy Arrival

Category: Automobile and Vehicle Commercials
Subcategory: Bespoke Luxury Coachbuilding
Concept ID: AV-078
Target Audience: Ultra-luxury sedan buyers and hospitality connoisseurs aged 35–65
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Opening the heavy rear door of a coachbuilt sedan on a rainy evening (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` presses the recessed stainless release in the door jamb (`@PRODUCT_REFERENCE`) and draws out the concealed bespoke umbrella smoothly.

## Creative Objective

Showcase iconic coachbuilt hospitality hidden inside the vehicle architecture.

## Why This Concept Works

The concealed door-jamb umbrella is legendary automotive theater that instantly signals ultra-luxury craft.

## Visual Hook

Fingertips press a flush circular door-jamb button—sliding a bespoke steel-handled umbrella cleanly out of the car door itself in pouring rain.

## Required References

- `@PERSON_REFERENCE`: Guest's hand (`@PERSON_REFERENCE`) wearing a tailored navy cashmere coat sleeve.
- `@PRODUCT_REFERENCE`: Bespoke obsidian-black coachbuilt luxury sedan door (`@PRODUCT_REFERENCE`) featuring a flush recessed circular stainless slot housing a tailored black umbrella with polished steel handle.
- `@LOCATION_REFERENCE`: Rain-slicked limestone private gallery driveway at twilight (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Guest's hand (`@PERSON_REFERENCE`) wearing a tailored navy cashmere coat sleeve)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Rain-slicked limestone private gallery driveway at twilight (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Bespoke obsidian-black coachbuilt luxury sedan door (`@PRODUCT_REFERENCE`) featuring a flush recessed circular stainless slot housing a tailored black umbrella with polished steel handle)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as the heavy rear door of `@PRODUCT_REFERENCE` swings open and `@PERSON_REFERENCE` touches the polished stainless umbrella pommel recessed in the jamb.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` draws the tailored black umbrella smoothly forward out of the drainage-lined door channel.

## Main Production Prompt

### A. Video Objective
Showcase iconic coachbuilt hospitality hidden inside the vehicle architecture.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Guest's hand (`@PERSON_REFERENCE`) wearing a tailored navy cashmere coat sleeve interacting naturally with Bespoke obsidian-black coachbuilt luxury sedan door (`@PRODUCT_REFERENCE`) featuring a flush recessed circular stainless slot housing a tailored black umbrella with polished steel handle.

### D. Environment, Physical Geography & Prop Continuity
Rain-slicked limestone private gallery driveway at twilight (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime aimed into the open rear door jamb, 24fps, crisp rain highlights.

### F. Lighting
Warm 3200K interior puddle illumination contrasting against cool rainy twilight outside.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as the heavy rear door of `@PRODUCT_REFERENCE` swings open and `@PERSON_REFERENCE` touches the polished stainless umbrella pommel recessed in the jamb.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` draws the tailored black umbrella smoothly forward out of the drainage-lined door channel.

### H. Audio
Crisp spring-eject metallic click, silky nylon umbrella glide, and steady evening rain outside. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid bent broken umbrella spokes, garbled door sill text, extra handles, or distorted fingers.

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

- **Formula:** `[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and vehicle warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod, tracking rig, or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/vehicle and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & automotive commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

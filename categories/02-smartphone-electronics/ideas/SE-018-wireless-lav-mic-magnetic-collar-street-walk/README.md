# SE-018: The Thumbnail Wireless Lav Mic Magnetic Collar Snap

Category: Smartphone and Electronics Advertisements
Subcategory: Creator Audio Gear
Concept ID: SE-018
Target Audience: YouTubers, street interviewers, and solo mobile creators aged 18–40
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing on a lively city avenue (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` snaps a thumbnail-sized magnetic wireless mic (`@PRODUCT_REFERENCE`) onto their jacket lapel in close-up, then turns smoothly toward camera ready to speak.

## Creative Objective

Show effortless one-second setup and ultra-compact on-camera discretion for solo creators.

## Why This Concept Works

Every mobile creator hates tangled cables and bulky clips; a clean one-handed magnetic snap sells convenience instantly.

## Visual Hook

Fingertips snap a coin-sized wireless mic cleanly onto a shirt collar with one crisp magnetic click before walking into golden-hour street bokeh.

## Required References

- `@PERSON_REFERENCE`: Young creator (`@PERSON_REFERENCE`) wearing an olive utility jacket over a clean cream t-shirt.
- `@PRODUCT_REFERENCE`: Coin-sized matte-charcoal wireless lavalier microphone (`@PRODUCT_REFERENCE`) with micro-perforated acoustic grille and magnetic backplate.
- `@LOCATION_REFERENCE`: Breezy golden-hour pedestrian city avenue (`@LOCATION_REFERENCE`) with blurred warm shopfronts and trees behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Young creator (`@PERSON_REFERENCE`) wearing an olive utility jacket over a clean cream t-shirt)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Breezy golden-hour pedestrian city avenue (`@LOCATION_REFERENCE`) with blurred warm shopfronts and trees behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Coin-sized matte-charcoal wireless lavalier microphone (`@PRODUCT_REFERENCE`) with micro-perforated acoustic grille and magnetic backplate)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Medium close-up as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` to their olive jacket lapel and snaps it cleanly into place via its magnetic backing.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` takes two natural steps forward as the gimbal tracks backward smoothly, keeping `@PRODUCT_REFERENCE` crisp on the collar.

## Main Production Prompt

### A. Video Objective
Show effortless one-second setup and ultra-compact on-camera discretion for solo creators.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Young creator (`@PERSON_REFERENCE`) wearing an olive utility jacket over a clean cream t-shirt interacting naturally with Coin-sized matte-charcoal wireless lavalier microphone (`@PRODUCT_REFERENCE`) with micro-perforated acoustic grille and magnetic backplate.

### D. Environment, Physical Geography & Prop Continuity
Breezy golden-hour pedestrian city avenue (`@LOCATION_REFERENCE`) with blurred warm shopfronts and trees behind. Fixed spatial positions throughout.

### E. Cinematography
50mm handheld gimbal medium close-up at 24fps, smooth backward walking follow.

### F. Lighting
Warm late-afternoon street sun (4300K) creating golden rim light on hair and jacket shoulders.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Medium close-up as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` to their olive jacket lapel and snaps it cleanly into place via its magnetic backing.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` takes two natural steps forward as the gimbal tracks backward smoothly, keeping `@PRODUCT_REFERENCE` crisp on the collar.

### H. Audio
Crisp magnetic snap foley, gentle jacket fabric rustle, and soft distant city ambiance that clears cleanly after the snap. No music.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid multiple mics appearing, distorted hands, shifting jacket collar, or garbled shopfront signs.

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
- **Duration:** 15 seconds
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

# FC-036: The Ultralight Ripstop Running Shell Dawn Breeze

Category: Fashion and Clothing Advertisements
Subcategory: Performance Running Apparel
Concept ID: FC-036
Target Audience: Runners, marathoners, and activewear buyers aged 20–48
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Striding steadily along a misty lakeside path at dawn (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` zips the chest collar of a featherweight ice-grey micro-ripstop windbreaker (`@PRODUCT_REFERENCE`) and accelerates smoothly into morning mist.

## Creative Objective

Show weightless wind protection and subtle safety reflectivity for early-morning runners.

## Why This Concept Works

Featherlight semi-translucent ripstop fluttering cleanly in dawn stride sells breathable packability.

## Visual Hook

At cool blue dawn, a whisper-thin 70g micro-ripstop running shell catches subtle silver reflective trim while gliding smoothly past lake mist.

## Required References

- `@PERSON_REFERENCE`: Runner (`@PERSON_REFERENCE`) wearing matte-black running tights and carbon-plated trainers.
- `@PRODUCT_REFERENCE`: Featherweight translucent-ice-grey micro-ripstop running windbreaker (`@PRODUCT_REFERENCE`) with subtle silver reflective back vent piping.
- `@LOCATION_REFERENCE`: Quiet misty lakeside paved running path at cool blue-gold dawn (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Runner (`@PERSON_REFERENCE`) wearing matte-black running tights and carbon-plated trainers)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet misty lakeside paved running path at cool blue-gold dawn (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Featherweight translucent-ice-grey micro-ripstop running windbreaker (`@PRODUCT_REFERENCE`) with subtle silver reflective back vent piping)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm side-tracking shot as `@PERSON_REFERENCE` runs steadily along the damp path, pulling the lightweight chest zip of `@PRODUCT_REFERENCE` snug.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera tracks slightly behind as silver reflective back vent piping catches soft dawn light through steady stride.

## Main Production Prompt

### A. Video Objective
Show weightless wind protection and subtle safety reflectivity for early-morning runners.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Runner (`@PERSON_REFERENCE`) wearing matte-black running tights and carbon-plated trainers wearing/styling Featherweight translucent-ice-grey micro-ripstop running windbreaker (`@PRODUCT_REFERENCE`) with subtle silver reflective back vent piping.

### D. Environment, Physical Geography & Prop Continuity
Quiet misty lakeside paved running path at cool blue-gold dawn (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking smoothly alongside the runner at chest height, 24fps.

### F. Lighting
Cool blue dawn mist (6200K) kissed by warm sunrise rim light tracing reflective back piping.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm side-tracking shot as `@PERSON_REFERENCE` runs steadily along the damp path, pulling the lightweight chest zip of `@PRODUCT_REFERENCE` snug.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera tracks slightly behind as silver reflective back vent piping catches soft dawn light through steady stride.

### H. Audio
Crisp rhythmic running shoe taps on damp asphalt, subtle whisper-thin nylon wind flutter, and steady athlete breathing. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid noisy bulky winter parka, garbled glowing neon logos, extra arms, or distorted stride.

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

# AV-095: The B-Pillar Flush Touch & Mirror Unfold Dawn Entry

Category: Automobile and Vehicle Commercials
Subcategory: EV Smart Access & Design
Concept ID: AV-095
Target Audience: Tech-forward urban drivers and minimalist EV buyers aged 24–48
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking calmly up to a matte-obsidian electric fastback at dawn (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` taps two fingertips against the gloss-black B-pillar sensor (`@PRODUCT_REFERENCE`), unfolding the side mirror and popping the flush handle simultaneously.

## Creative Objective

Showcase keyless smartphone-free B-pillar convenience and coordinated welcome choreography.

## Why This Concept Works

Coordinated mirror unfold + flush handle pop in one pillar touch feels effortlessly futuristic.

## Visual Hook

Fingertips brush a seamless gloss-black door pillar—waking the sculpted side mirror and flush handle in one fluid welcome motion.

## Required References

- `@PERSON_REFERENCE`: Commuter (`@PERSON_REFERENCE`) wearing a clean slate trench coat approaching the driver door.
- `@PRODUCT_REFERENCE`: Seamless matte-obsidian electric fastback (`@PRODUCT_REFERENCE`) with gloss-black B-pillar capacitive unlock pad and power-folding sculpted side mirror.
- `@LOCATION_REFERENCE`: Clean wet concrete morning courtyard (`@LOCATION_REFERENCE`) in crisp blue-silver dawn light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Commuter (`@PERSON_REFERENCE`) wearing a clean slate trench coat approaching the driver door)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean wet concrete morning courtyard (`@LOCATION_REFERENCE`) in crisp blue-silver dawn light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Seamless matte-obsidian electric fastback (`@PRODUCT_REFERENCE`) with gloss-black B-pillar capacitive unlock pad and power-folding sculpted side mirror)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm side-flank shot as `@PERSON_REFERENCE` steps up to `@PRODUCT_REFERENCE` and touches two fingers lightly onto the gloss-black B-pillar.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the sculpted side mirror unfolds smoothly outward while the flush door handle extends cleanly to meet their hand.

## Main Production Prompt

### A. Video Objective
Showcase keyless smartphone-free B-pillar convenience and coordinated welcome choreography.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Commuter (`@PERSON_REFERENCE`) wearing a clean slate trench coat approaching the driver door interacting naturally with Seamless matte-obsidian electric fastback (`@PRODUCT_REFERENCE`) with gloss-black B-pillar capacitive unlock pad and power-folding sculpted side mirror.

### D. Environment, Physical Geography & Prop Continuity
Clean wet concrete morning courtyard (`@LOCATION_REFERENCE`) in crisp blue-silver dawn light. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens angled along the driver door flank, 24fps.

### F. Lighting
Cool silver dawn architectural light (5800K) catching matte obsidian paint and gloss B-pillar glass.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm side-flank shot as `@PERSON_REFERENCE` steps up to `@PRODUCT_REFERENCE` and touches two fingers lightly onto the gloss-black B-pillar.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the sculpted side mirror unfolds smoothly outward while the flush door handle extends cleanly to meet their hand.

### H. Audio
Subtle capacitive welcome chime pip, whisper-quiet mirror servo glide, and crisp morning footsteps. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked mirror hinge, garbled glowing pillar keypad digits, extra handles, or distorted hands.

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

# SE-061: The Pen-Sized Titanium Electric Driver Hardware Repair

Category: Smartphone and Electronics Advertisements
Subcategory: Pro Tools & Electronics Repair
Concept ID: SE-061
Target Audience: PC builders, right-to-repair makers, and gadget tinkerers aged 18–45
Recommended Platform: YouTube Shorts / TikTok / Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Over a dark silicone repair mat (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` touches a pen-sized titanium electric screwdriver (`@PRODUCT_REFERENCE`) onto a tiny aluminum laptop screw and drives it flush with smooth silent torque.

## Creative Objective

Highlight precision concentricity, effortless control, and repair empowerment.

## Why This Concept Works

Watching a micro-screw spin smoothly flush without stripping satisfies every maker and PC builder.

## Visual Hook

Macro shot of a pen-sized titanium electric driver spinning a tiny Torx screw cleanly into an aluminum chassis with zero wobble.

## Required References

- `@PERSON_REFERENCE`: Technician's hand (`@PERSON_REFERENCE`) wearing a clean matte-black ESD-safe cuff.
- `@PRODUCT_REFERENCE`: Pen-sized knurled brushed-titanium precision electric screwdriver (`@PRODUCT_REFERENCE`) with magnetic S2 steel micro-bit and dual-button forward/reverse rocker.
- `@LOCATION_REFERENCE`: Dark grey silicone electronics repair mat (`@LOCATION_REFERENCE`) with brushed-aluminum laptop underside and neatly organized magnetic screw tray.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Technician's hand (`@PERSON_REFERENCE`) wearing a clean matte-black ESD-safe cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark grey silicone electronics repair mat (`@LOCATION_REFERENCE`) with brushed-aluminum laptop underside and neatly organized magnetic screw tray)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Pen-sized knurled brushed-titanium precision electric screwdriver (`@PRODUCT_REFERENCE`) with magnetic S2 steel micro-bit and dual-button forward/reverse rocker)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm macro as `@PERSON_REFERENCE` aligns the magnetic tip of `@PRODUCT_REFERENCE` cleanly onto the tiny silver screw head.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the micro-bit spins smoothly and stops cleanly as the screw seats flush into the aluminum chassis.

## Main Production Prompt

### A. Video Objective
Highlight precision concentricity, effortless control, and repair empowerment.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Technician's hand (`@PERSON_REFERENCE`) wearing a clean matte-black ESD-safe cuff interacting naturally with Pen-sized knurled brushed-titanium precision electric screwdriver (`@PRODUCT_REFERENCE`) with magnetic S2 steel micro-bit and dual-button forward/reverse rocker.

### D. Environment, Physical Geography & Prop Continuity
Dark grey silicone electronics repair mat (`@LOCATION_REFERENCE`) with brushed-aluminum laptop underside and neatly organized magnetic screw tray. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at 45-degree workbench angle, 24fps, crisp metallic focus.

### F. Lighting
Clean overhead workbench LED strip (5400K) catching brushed titanium and micro-bit facets.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm macro as `@PERSON_REFERENCE` aligns the magnetic tip of `@PRODUCT_REFERENCE` cleanly onto the tiny silver screw head.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the micro-bit spins smoothly and stops cleanly as the screw seats flush into the aluminum chassis.

### H. Audio
Subtle high-precision micro-gearbox hum, crisp magnetic bit click, and quiet workbench room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wobbling crooked bit, extra screws teleporting, garbled chassis text, or distorted fingers.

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
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

# SE-056: The 8mm Titanium Magnetic Power Bank Lounge Snap

Category: Smartphone and Electronics Advertisements
Subcategory: Power & Charging
Concept ID: SE-056
Target Audience: Frequent flyers, commuters, and mobile power users aged 22–48
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit airport lounge table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` glides an 8mm titanium magnetic battery (`@PRODUCT_REFERENCE`) cleanly onto the back of their smartphone, snapping flush with zero camera-bump overlap.

## Creative Objective

Show pocket-friendly ultra-thin magnetic battery alignment without dangling cables.

## Why This Concept Works

Every traveler hates bulky battery bricks; seeing a flush 8mm titanium slab snap onto a phone sells effortless travel power.

## Visual Hook

Side-profile macro proves an 8mm titanium wireless battery adds almost zero bulk when snapped onto a smartphone.

## Required References

- `@PERSON_REFERENCE`: Traveler's hand (`@PERSON_REFERENCE`) wearing a clean navy cashmere travel hoodie cuff.
- `@PRODUCT_REFERENCE`: Ultra-thin 8mm bead-blasted titanium magnetic wireless power bank (`@PRODUCT_REFERENCE`) aligned flush against the back of a matte-black smartphone.
- `@LOCATION_REFERENCE`: Sunlit modern airport departure lounge oak side table (`@LOCATION_REFERENCE`) with soft blurred tarmac windows behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler's hand (`@PERSON_REFERENCE`) wearing a clean navy cashmere travel hoodie cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit modern airport departure lounge oak side table (`@LOCATION_REFERENCE`) with soft blurred tarmac windows behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-thin 8mm bead-blasted titanium magnetic wireless power bank (`@PRODUCT_REFERENCE`) aligned flush against the back of a matte-black smartphone)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm side-profile as `@PERSON_REFERENCE` brings `@PRODUCT_REFERENCE` close to the smartphone back and lets magnets pull it flush with a crisp snap.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the slim combined unit effortlessly in one hand, showing clean camera-island clearance.

## Main Production Prompt

### A. Video Objective
Show pocket-friendly ultra-thin magnetic battery alignment without dangling cables.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Traveler's hand (`@PERSON_REFERENCE`) wearing a clean navy cashmere travel hoodie cuff interacting naturally with Ultra-thin 8mm bead-blasted titanium magnetic wireless power bank (`@PRODUCT_REFERENCE`) aligned flush against the back of a matte-black smartphone.

### D. Environment, Physical Geography & Prop Continuity
Sunlit modern airport departure lounge oak side table (`@LOCATION_REFERENCE`) with soft blurred tarmac windows behind. Fixed spatial positions throughout.

### E. Cinematography
85mm side-profile macro transitioning to 45-degree hero view, 24fps.

### F. Lighting
Bright clean lounge window daylight (5400K) catching bead-blasted titanium edges.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm side-profile as `@PERSON_REFERENCE` brings `@PRODUCT_REFERENCE` close to the smartphone back and lets magnets pull it flush with a crisp snap.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the slim combined unit effortlessly in one hand, showing clean camera-island clearance.

### H. Audio
Crisp magnetic snap foley and quiet muted airport lounge ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid overlapping camera lenses, shifting battery thickness, extra cables, or distorted fingers.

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

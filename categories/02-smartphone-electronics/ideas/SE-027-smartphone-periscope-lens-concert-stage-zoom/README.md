# SE-027: The Smartphone Periscope Telephoto Macro-to-Stage Reveal

Category: Smartphone and Electronics Advertisements
Subcategory: Mobile Photography
Concept ID: SE-027
Target Audience: Mobile photographers, concertgoers, and smartphone upgraders aged 18–40
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

From an atmospheric amphitheater balcony (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` holds a matte-titanium smartphone (`@PRODUCT_REFERENCE`) steady toward distant golden stage lights, while the camera glides past the rectangular periscope lens glass.

## Creative Objective

Highlight flagship optical periscope telephoto glass without fake screen UI overlays.

## Why This Concept Works

Focusing on the physical rectangular periscope prism catching distant stage lights feels authentic and optically grounded.

## Visual Hook

Macro reflection of distant warm stage lights inside the rectangular sapphire periscope lens window.

## Required References

- `@PERSON_REFERENCE`: Concertgoer's hands (`@PERSON_REFERENCE`) wearing a clean black leather jacket cuff.
- `@PRODUCT_REFERENCE`: Matte-titanium smartphone (`@PRODUCT_REFERENCE`) with distinct rectangular sapphire periscope telephoto lens window on the rear camera island.
- `@LOCATION_REFERENCE`: Atmospheric dark outdoor amphitheater balcony at dusk (`@LOCATION_REFERENCE`) with warm blurred stage bokeh lights far in the distance.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Concertgoer's hands (`@PERSON_REFERENCE`) wearing a clean black leather jacket cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Atmospheric dark outdoor amphitheater balcony at dusk (`@LOCATION_REFERENCE`) with warm blurred stage bokeh lights far in the distance)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-titanium smartphone (`@PRODUCT_REFERENCE`) with distinct rectangular sapphire periscope telephoto lens window on the rear camera island)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of the rectangular periscope lens on `@PRODUCT_REFERENCE` held steady by `@PERSON_REFERENCE`, reflecting tiny warm amphitheater stage lights.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth subtle rack-focus and pull-back revealing `@PERSON_REFERENCE` framing the distant glowing stage calmly above the crowd silhouette.

## Main Production Prompt

### A. Video Objective
Highlight flagship optical periscope telephoto glass without fake screen UI overlays.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Concertgoer's hands (`@PERSON_REFERENCE`) wearing a clean black leather jacket cuff interacting naturally with Matte-titanium smartphone (`@PRODUCT_REFERENCE`) with distinct rectangular sapphire periscope telephoto lens window on the rear camera island.

### D. Environment, Physical Geography & Prop Continuity
Atmospheric dark outdoor amphitheater balcony at dusk (`@LOCATION_REFERENCE`) with warm blurred stage bokeh lights far in the distance. Fixed spatial positions throughout.

### E. Cinematography
85mm cinema macro lens at 24fps, rack focus from camera island to distant warm bokeh.

### F. Lighting
Cool blue twilight sky ambient (6200K) + warm golden stage bokeh reflections (3200K) across the sapphire lens.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of the rectangular periscope lens on `@PRODUCT_REFERENCE` held steady by `@PERSON_REFERENCE`, reflecting tiny warm amphitheater stage lights.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth subtle rack-focus and pull-back revealing `@PERSON_REFERENCE` framing the distant glowing stage calmly above the crowd silhouette.

### H. Audio
Soft distant amphitheater crowd hush and subtle evening breeze. No copyrighted music, no dialogue.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid garbled smartphone screen UI, extra camera lenses, deformed hands, or strobing stage flashes.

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

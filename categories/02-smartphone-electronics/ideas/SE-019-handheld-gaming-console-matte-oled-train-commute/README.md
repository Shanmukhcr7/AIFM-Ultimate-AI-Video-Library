# SE-019: The Matte-OLED Handheld Gaming Console Evening Train Commute

Category: Smartphone and Electronics Advertisements
Subcategory: Gaming Hardware
Concept ID: SE-019
Target Audience: PC & console gamers and commuters aged 18–38
Recommended Platform: TikTok / YouTube Shorts / Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Seated beside a blue-hour train window (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` holds an ergonomic handheld gaming console (`@PRODUCT_REFERENCE`), thumbs adjusting naturally on the precision sticks while soft city lights drift past outside.

## Creative Objective

Sell portable console ergonomics and the calm escape of evening commute gaming.

## Why This Concept Works

Blue-hour train window light creates cinematic mood immediately while putting the sculpted grip geometry front and center.

## Visual Hook

Warm train cabin light contrasts against cool dusk window reflections as thumbs settle onto sculpted matte-graphite joysticks.

## Required References

- `@PERSON_REFERENCE`: Commuter (`@PERSON_REFERENCE`) wearing a slate hoodie and wireless earbuds seated by a train window.
- `@PRODUCT_REFERENCE`: Ergonomic matte-graphite handheld gaming console (`@PRODUCT_REFERENCE`) with precision thumbsticks, textured grips, and unlit dark center screen to keep UI clean.
- `@LOCATION_REFERENCE`: Quiet modern commuter train interior at blue-hour dusk (`@LOCATION_REFERENCE`) with soft city lights streaking calmly outside the window.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Commuter (`@PERSON_REFERENCE`) wearing a slate hoodie and wireless earbuds seated by a train window)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet modern commuter train interior at blue-hour dusk (`@LOCATION_REFERENCE`) with soft city lights streaking calmly outside the window)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ergonomic matte-graphite handheld gaming console (`@PRODUCT_REFERENCE`) with precision thumbsticks, textured grips, and unlit dark center screen to keep UI clean)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Over-the-shoulder medium close-up of `@PERSON_REFERENCE` holding `@PRODUCT_REFERENCE` steady as cool blue-hour lights glide smoothly past the train glass.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle camera arc around the left grip showing thumbstick control and ergonomic palm contour in crisp warm cabin rim light.

## Main Production Prompt

### A. Video Objective
Sell portable console ergonomics and the calm escape of evening commute gaming.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Commuter (`@PERSON_REFERENCE`) wearing a slate hoodie and wireless earbuds seated by a train window interacting naturally with Ergonomic matte-graphite handheld gaming console (`@PRODUCT_REFERENCE`) with precision thumbsticks, textured grips, and unlit dark center screen to keep UI clean.

### D. Environment, Physical Geography & Prop Continuity
Quiet modern commuter train interior at blue-hour dusk (`@LOCATION_REFERENCE`) with soft city lights streaking calmly outside the window. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens over-the-shoulder three-quarter framing, 24fps, gentle natural train sway.

### F. Lighting
Cool blue-hour window ambient (6500K) balanced with warm overhead cabin reading light (3400K).

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Over-the-shoulder medium close-up of `@PERSON_REFERENCE` holding `@PRODUCT_REFERENCE` steady as cool blue-hour lights glide smoothly past the train glass.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle camera arc around the left grip showing thumbstick control and ergonomic palm contour in crisp warm cabin rim light.

### H. Audio
Soft rhythmic commuter rail hum, subtle tactile thumbstick clicks, and calm cabin atmosphere. No music.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid extra buttons/joysticks, deformed thumbs, garbled game UI text, or flickering window streaks.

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

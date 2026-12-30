# FC-034: The Sculpted Espresso Rib-Knit Midi Dress Studio Turn

Category: Fashion and Clothing Advertisements
Subcategory: Modern Womenswear & Knitwear
Concept ID: FC-034
Target Audience: Minimalist fashion buyers aged 22–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing inside a warm travertine studio (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` walks calmly across a diagonal sunbeam in a sculpted espresso rib-knit midi dress (`@PRODUCT_REFERENCE`), turning smoothly to show its fluid flared skirt.

## Creative Objective

Showcase figure-skimming rib elasticity paired with an effortless flared drape.

## Why This Concept Works

Diagonal architectural window shadows sliding over deep espresso knit ribs create instant editorial luxury.

## Visual Hook

Warm architectural window shadow cuts diagonally across a sculpted espresso rib-knit midi dress as the flared hem sways gently.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) wearing minimal gold cuff bracelet and sleek heeled leather mules.
- `@PRODUCT_REFERENCE`: Sculpted espresso-brown fine-ribbed viscose-silk knit midi dress (`@PRODUCT_REFERENCE`) with architectural square neckline and fluid flared hem.
- `@LOCATION_REFERENCE`: Warm sunlit minimalist travertine studio gallery (`@LOCATION_REFERENCE`) with tall arched shadow cast across the floor.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) wearing minimal gold cuff bracelet and sleek heeled leather mules)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit minimalist travertine studio gallery (`@LOCATION_REFERENCE`) with tall arched shadow cast across the floor)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted espresso-brown fine-ribbed viscose-silk knit midi dress (`@PRODUCT_REFERENCE`) with architectural square neckline and fluid flared hem)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm arc as `@PERSON_REFERENCE` steps calmly across the warm travertine sunbeam wearing `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pivots gracefully to her left, letting the flared espresso rib-knit hem ripple cleanly.

## Main Production Prompt

### A. Video Objective
Showcase figure-skimming rib elasticity paired with an effortless flared drape.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) wearing minimal gold cuff bracelet and sleek heeled leather mules wearing/styling Sculpted espresso-brown fine-ribbed viscose-silk knit midi dress (`@PRODUCT_REFERENCE`) with architectural square neckline and fluid flared hem.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit minimalist travertine studio gallery (`@LOCATION_REFERENCE`) with tall arched shadow cast across the floor. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal arc moving smoothly around the model at mid-body height, 24fps.

### F. Lighting
Warm 4600K directional window sunbeams casting clean architectural shadows across travertine.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm arc as `@PERSON_REFERENCE` steps calmly across the warm travertine sunbeam wearing `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pivots gracefully to her left, letting the flared espresso rib-knit hem ripple cleanly.

### H. Audio
Soft fine-knit skirt swish, crisp quiet leather mule steps on travertine, and serene studio room tone. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny cheap spandex sheen, wavy crooked knit ribs, extra arms, or distorted face.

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

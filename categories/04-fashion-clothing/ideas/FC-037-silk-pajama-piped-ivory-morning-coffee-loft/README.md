# FC-037: The Contrast-Piped Ivory Silk Lounge Set Morning

Category: Fashion and Clothing Advertisements
Subcategory: Luxury Sleepwear & Lounge
Concept ID: FC-037
Target Audience: Gift buyers and luxury loungewear shoppers aged 24–55
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking calmly toward sunlit French balcony doors (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` wears a tailored ivory mulberry silk lounge shirt (`@PRODUCT_REFERENCE`) with crisp espresso piping, taking a quiet morning sip of espresso.

## Creative Objective

Elevate classic piped silk sleepwear into serene morning luxury.

## Why This Concept Works

22-momme silk sheen + crisp espresso contrast piping in morning curtain light is timeless gift-able luxury.

## Visual Hook

Soft morning sunlight glides over 22-momme ivory silk and crisp espresso contrast piping beside swaying sheer balcony curtains.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) with relaxed natural morning hair holding a warm ceramic espresso cup.
- `@PRODUCT_REFERENCE`: Tailored 22-momme ivory mulberry silk pajama shirt (`@PRODUCT_REFERENCE`) accented with crisp espresso-brown contrast piping along notch lapels and cuffs.
- `@LOCATION_REFERENCE`: Sunlit minimalist French-door bedroom balcony (`@LOCATION_REFERENCE`) with sheer linen curtains swaying gently.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) with relaxed natural morning hair holding a warm ceramic espresso cup)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist French-door bedroom balcony (`@LOCATION_REFERENCE`) with sheer linen curtains swaying gently)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tailored 22-momme ivory mulberry silk pajama shirt (`@PRODUCT_REFERENCE`) accented with crisp espresso-brown contrast piping along notch lapels and cuffs)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm shot as `@PERSON_REFERENCE` walks calmly toward the open sunlit French doors with ivory silk cuffs catching soft breeze.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently beside the swaying sheer linen curtain and raises her ceramic cup calmly.

## Main Production Prompt

### A. Video Objective
Elevate classic piped silk sleepwear into serene morning luxury.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) with relaxed natural morning hair holding a warm ceramic espresso cup wearing/styling Tailored 22-momme ivory mulberry silk pajama shirt (`@PRODUCT_REFERENCE`) accented with crisp espresso-brown contrast piping along notch lapels and cuffs.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist French-door bedroom balcony (`@LOCATION_REFERENCE`) with sheer linen curtains swaying gently. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens on gentle slow push-in, 24fps.

### F. Lighting
Warm 4700K morning sunlight streaming softly through sheer white balcony curtains.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm shot as `@PERSON_REFERENCE` walks calmly toward the open sunlit French doors with ivory silk cuffs catching soft breeze.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently beside the swaying sheer linen curtain and raises her ceramic cup calmly.

### H. Audio
Soft silk fabric whisper, gentle curtain breeze rustle, and peaceful morning birdsong. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wrinkled cheap polyester satin, crooked blurry piping lines, extra fingers, or garbled cup text.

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

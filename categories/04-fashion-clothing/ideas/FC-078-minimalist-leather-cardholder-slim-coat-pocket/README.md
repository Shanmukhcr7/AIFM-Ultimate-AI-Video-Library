# FC-078: The Epsom Calfskin Slim Cardholder Breast-Pocket Slip

Category: Fashion and Clothing Advertisements
Subcategory: Small Leather Goods & Tailoring
Concept ID: FC-078
Target Audience: Minimalist executives and luxury gift buyers aged 24–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing in crisp morning light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` holds a paper-thin slate-blue Epsom calfskin cardholder (`@PRODUCT_REFERENCE`) briefly to show its razor-slim edge, then slides it neatly into a charcoal blazer breast pocket.

## Creative Objective

Show zero-bulge tailoring compatibility and crisp Epsom leather grain.

## Why This Concept Works

Every suit wearer hates bulky pockets; proving zero breast-pocket bulge sells slim cardholders instantly.

## Visual Hook

A paper-thin slate-blue Epsom calfskin cardholder glides silently into an inner blazer breast pocket—zero chest bulge.

## Required References

- `@PERSON_REFERENCE`: Executive's hand (`@PERSON_REFERENCE`) wearing a crisp white shirt cuff.
- `@PRODUCT_REFERENCE`: Paper-thin slate-blue French Epsom-calfskin 4-slot cardholder (`@PRODUCT_REFERENCE`) with crisp white linen saddle stitching and zero bulk.
- `@LOCATION_REFERENCE`: Tailored charcoal worsted-wool blazer chest pocket (`@LOCATION_REFERENCE`) in soft morning office light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Executive's hand (`@PERSON_REFERENCE`) wearing a crisp white shirt cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Tailored charcoal worsted-wool blazer chest pocket (`@LOCATION_REFERENCE`) in soft morning office light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Paper-thin slate-blue French Epsom-calfskin 4-slot cardholder (`@PRODUCT_REFERENCE`) with crisp white linen saddle stitching and zero bulk)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` turns `@PRODUCT_REFERENCE` slightly sideways to reveal its razor-slim profile.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slips `@PRODUCT_REFERENCE` smoothly inside the charcoal blazer breast pocket leaving a completely flat lapel.

## Main Production Prompt

### A. Video Objective
Show zero-bulge tailoring compatibility and crisp Epsom leather grain.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Executive's hand (`@PERSON_REFERENCE`) wearing a crisp white shirt cuff wearing/styling Paper-thin slate-blue French Epsom-calfskin 4-slot cardholder (`@PRODUCT_REFERENCE`) with crisp white linen saddle stitching and zero bulk.

### D. Environment, Physical Geography & Prop Continuity
Tailored charcoal worsted-wool blazer chest pocket (`@LOCATION_REFERENCE`) in soft morning office light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at chest-pocket height, 24fps.

### F. Lighting
Soft morning window light (5100K) catching fine cross-hatched Epsom leather grain and worsted wool.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` turns `@PRODUCT_REFERENCE` slightly sideways to reveal its razor-slim profile.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slips `@PRODUCT_REFERENCE` smoothly inside the charcoal blazer breast pocket leaving a completely flat lapel.

### H. Audio
Crisp fine Epsom leather brush against silk blazer lining and quiet morning office stillness. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thick bulky folded wallet, garbled embossed card text, crooked lapel, or distorted fingers.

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
- **Duration:** 8 seconds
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

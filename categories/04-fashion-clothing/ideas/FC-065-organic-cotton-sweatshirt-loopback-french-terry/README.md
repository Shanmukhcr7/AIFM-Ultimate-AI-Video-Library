# FC-065: The 480gsm Loopback French-Terry Crewneck Gusset

Category: Fashion and Clothing Advertisements
Subcategory: Elevated Streetwear & Basics
Concept ID: FC-065
Target Audience: Quality-focused streetwear buyers aged 18–40
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing in a sunlit loft studio (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` tugs the sturdy ribbed cuff and smooths the chest V-insert gusset of a 480gsm heather-ash crewneck (`@PRODUCT_REFERENCE`).

## Creative Objective

Highlight heritage athletic construction details (V-gusset, flatlock seams, 480gsm weight).

## Why This Concept Works

Showing true heritage sweatshirt details educates buyers instantly on why heavyweight French terry lasts.

## Visual Hook

Macro close-up of flatlock stitching and a classic V-insert collar gusset on 480gsm heather-ash French terry.

## Required References

- `@PERSON_REFERENCE`: Creator (`@PERSON_REFERENCE`) wearing relaxed charcoal trousers and silver chain.
- `@PRODUCT_REFERENCE`: Heavyweight 480gsm heather-ash organic cotton loopback French-terry crewneck sweatshirt (`@PRODUCT_REFERENCE`) with vintage V-insert collar gusset and flatlock seams.
- `@LOCATION_REFERENCE`: Sunlit minimalist oak-floor loft studio (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator (`@PERSON_REFERENCE`) wearing relaxed charcoal trousers and silver chain)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist oak-floor loft studio (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavyweight 480gsm heather-ash organic cotton loopback French-terry crewneck sweatshirt (`@PRODUCT_REFERENCE`) with vintage V-insert collar gusset and flatlock seams)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up panning cleanly across the classic V-insert collar gusset and flatlock seam of `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pulls the dense ribbed cuff gently down toward their wrist and releases.

## Main Production Prompt

### A. Video Objective
Highlight heritage athletic construction details (V-gusset, flatlock seams, 480gsm weight).

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Creator (`@PERSON_REFERENCE`) wearing relaxed charcoal trousers and silver chain wearing/styling Heavyweight 480gsm heather-ash organic cotton loopback French-terry crewneck sweatshirt (`@PRODUCT_REFERENCE`) with vintage V-insert collar gusset and flatlock seams.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist oak-floor loft studio (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm chest-to-cuff close-up on smooth slider, 24fps.

### F. Lighting
Crisp morning window daylight (5100K) grazing mottled heather-ash cotton knit and flatlock seams.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up panning cleanly across the classic V-insert collar gusset and flatlock seam of `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pulls the dense ribbed cuff gently down toward their wrist and releases.

### H. Audio
Crisp dry heavyweight cotton fleece brush and quiet loft studio stillness. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thin shiny polyester hoodie, garbled chest college lettering, sagging collar, or distorted fingers.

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

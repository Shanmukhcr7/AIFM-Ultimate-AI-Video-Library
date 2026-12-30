# FC-050: The Architectural Charcoal Wool Maxi Coat Runway Walk

Category: Fashion and Clothing Advertisements
Subcategory: Editorial Runway & Couture
Concept ID: FC-050
Target Audience: High-fashion buyers, stylists, and editorial viewers aged 20–50
Recommended Platform: Instagram Reels / TikTok / YouTube (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Striding with calm architectural poise down a sunlit raw-concrete gallery runway (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` sweeps an ankle-length charcoal wool maxi coat (`@PRODUCT_REFERENCE`) through dramatic shafts of morning light.

## Creative Objective

Showcase dramatic silhouette volume, sharp shoulder tailoring, and editorial runway presence.

## Why This Concept Works

Low-angle runway tracking through brutalist concrete light shafts turns pure tailoring into monumental cinema.

## Visual Hook

Dead-straight low-angle runway tracking glide—an architectural charcoal wool maxi coat sweeps powerfully through tall shafts of brutalist concrete light.

## Required References

- `@PERSON_REFERENCE`: Runway model (`@PERSON_REFERENCE`) with sleek pulled-back hair and composed editorial expression.
- `@PRODUCT_REFERENCE`: Sweeping ankle-length architectural charcoal-slate virgin wool maxi coat (`@PRODUCT_REFERENCE`) with sharp sculpted shoulders and concealed placket.
- `@LOCATION_REFERENCE`: Minimalist sunlit raw-concrete brutalist gallery runway (`@LOCATION_REFERENCE`) with dramatic tall shaft of morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Runway model (`@PERSON_REFERENCE`) with sleek pulled-back hair and composed editorial expression)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist sunlit raw-concrete brutalist gallery runway (`@LOCATION_REFERENCE`) with dramatic tall shaft of morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sweeping ankle-length architectural charcoal-slate virgin wool maxi coat (`@PRODUCT_REFERENCE`) with sharp sculpted shoulders and concealed placket)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Low 35mm backward tracking shot as `@PERSON_REFERENCE` strides confidently through the first bright light shaft with the maxi hem of `@PRODUCT_REFERENCE` sweeping fluidly.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` halts cleanly on mark in the final light beam, holding commanding architectural stillness.

## Main Production Prompt

### A. Video Objective
Showcase dramatic silhouette volume, sharp shoulder tailoring, and editorial runway presence.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Runway model (`@PERSON_REFERENCE`) with sleek pulled-back hair and composed editorial expression wearing/styling Sweeping ankle-length architectural charcoal-slate virgin wool maxi coat (`@PRODUCT_REFERENCE`) with sharp sculpted shoulders and concealed placket.

### D. Environment, Physical Geography & Prop Continuity
Minimalist sunlit raw-concrete brutalist gallery runway (`@LOCATION_REFERENCE`) with dramatic tall shaft of morning light. Fixed spatial positions throughout.

### E. Cinematography
35mm low-angle gimbal tracking backward steadily ahead of the stride, 24fps.

### F. Lighting
Dramatic crisp 5200K morning light shafts slicing across raw concrete against clean charcoal wool.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Low 35mm backward tracking shot as `@PERSON_REFERENCE` strides confidently through the first bright light shaft with the maxi hem of `@PRODUCT_REFERENCE` sweeping fluidly.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` halts cleanly on mark in the final light beam, holding commanding architectural stillness.

### H. Audio
Crisp commanding leather-boot steps echoing subtly across raw concrete and clean wool maxi hem sweep. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid noisy crowd cheering, distracting neon runway screens, crooked shoulder pads, or distorted face.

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
- **Duration:** 15 seconds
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

# FC-071: The Waxed-Cotton Olive Bucket Hat Raindrop Shake

Category: Fashion and Clothing Advertisements
Subcategory: Headwear & Utility Accessories
Concept ID: FC-071
Target Audience: Gorpcore, festival, and rainy-day streetwear buyers aged 18–42
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Pausing on a misty evergreen trail (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` flicks the multi-stitched brim of a matte-olive waxed bucket hat (`@PRODUCT_REFERENCE`), shaking crystal raindrops cleanly off the water-repellent brim.

## Creative Objective

Show practical weatherproof headwear structure and crisp multi-stitched brim stiffness.

## Why This Concept Works

Watching beaded rain fly off a waxed bucket hat brim in slow crisp detail sells durability in 8 seconds.

## Visual Hook

Fingertips flick the stitched brim of a waxed-cotton bucket hat—sending beaded raindrops flying cleanly off dry olive canvas.

## Required References

- `@PERSON_REFERENCE`: Creator (`@PERSON_REFERENCE`) wearing a clean slate rain shell jacket.
- `@PRODUCT_REFERENCE`: Structured matte-olive waxed-cotton rain bucket hat (`@PRODUCT_REFERENCE`) with multi-stitched sloped brim and subtle tonal chin cord.
- `@LOCATION_REFERENCE`: Misty evergreen park trail in light steady afternoon rain (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator (`@PERSON_REFERENCE`) wearing a clean slate rain shell jacket)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty evergreen park trail in light steady afternoon rain (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Structured matte-olive waxed-cotton rain bucket hat (`@PRODUCT_REFERENCE`) with multi-stitched sloped brim and subtle tonal chin cord)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of crystal raindrops beaded cleanly along the sloped stitched brim of `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gives the brim edge one light crisp flick, sending droplets flying cleanly off.

## Main Production Prompt

### A. Video Objective
Show practical weatherproof headwear structure and crisp multi-stitched brim stiffness.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Creator (`@PERSON_REFERENCE`) wearing a clean slate rain shell jacket wearing/styling Structured matte-olive waxed-cotton rain bucket hat (`@PRODUCT_REFERENCE`) with multi-stitched sloped brim and subtle tonal chin cord.

### D. Environment, Physical Geography & Prop Continuity
Misty evergreen park trail in light steady afternoon rain (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro prime at brim height, 24fps.

### F. Lighting
Cool overcast rainy forest daylight (5900K) sparkling on water beads along the stitched brim.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of crystal raindrops beaded cleanly along the sloped stitched brim of `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gives the brim edge one light crisp flick, sending droplets flying cleanly off.

### H. Audio
Crisp stiff waxed-canvas flick snap, delicate water droplet spray, and gentle rain patter on leaves. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid floppy soaked soggy cotton hat, garbled front embroidered patches, extra cords, or distorted fingers.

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

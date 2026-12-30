# FC-085: The Sculpted Ivory Ribbed Tank & Sand Linen Trouser

Category: Fashion and Clothing Advertisements
Subcategory: Minimalist Summer Essentials
Concept ID: FC-085
Target Audience: Capsule-wardrobe & modern essentials buyers aged 20–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking calmly across a sunlit plaster terrace (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pairs a clean high-neck ivory ribbed tank (`@PRODUCT_REFERENCE`) with fluid high-waisted sand linen trousers, pausing lightly in warm coastal breeze.

## Creative Objective

Show clean silhouette balance between fitted high-neck rib and fluid wide linen.

## Why This Concept Works

Fitted tank + wide pleated linen trouser is the #1 minimalist summer uniform on Instagram and Pinterest.

## Visual Hook

Effortless two-piece capsule perfection—clean ivory high-neck cotton rib meeting breezy pleated sand linen in warm afternoon sun.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing minimal gold collar necklace and leather slides.
- `@PRODUCT_REFERENCE`: Clean high-neck ivory organic-cotton 1x1 rib tank (`@PRODUCT_REFERENCE`) tucked smoothly into breezy high-waisted sand-beige wide-leg linen trousers.
- `@LOCATION_REFERENCE`: Sunlit minimalist white-plaster Mediterranean terrace (`@LOCATION_REFERENCE`) with warm terracotta shadow.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing minimal gold collar necklace and leather slides)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist white-plaster Mediterranean terrace (`@LOCATION_REFERENCE`) with warm terracotta shadow)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clean high-neck ivory organic-cotton 1x1 rib tank (`@PRODUCT_REFERENCE`) tucked smoothly into breezy high-waisted sand-beige wide-leg linen trousers)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` strolls calmly across warm sunlit plaster wearing `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses near the sunlit wall and slips both hands calmly into her deep linen trouser pockets.

## Main Production Prompt

### A. Video Objective
Show clean silhouette balance between fitted high-neck rib and fluid wide linen.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing minimal gold collar necklace and leather slides wearing/styling Clean high-neck ivory organic-cotton 1x1 rib tank (`@PRODUCT_REFERENCE`) tucked smoothly into breezy high-waisted sand-beige wide-leg linen trousers.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist white-plaster Mediterranean terrace (`@LOCATION_REFERENCE`) with warm terracotta shadow. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking smoothly at mid-body height, 24fps.

### F. Lighting
Warm crisp afternoon Mediterranean sunlight (4600K) sculpting clean rib lines and breezy linen folds.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` strolls calmly across warm sunlit plaster wearing `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses near the sunlit wall and slips both hands calmly into her deep linen trouser pockets.

### H. Audio
Soft breezy sand linen trouser swish and quiet warm afternoon coastal stillness. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid translucent thin tank top, stiff wrinkled jeans, extra pockets, or distorted hands.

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

# FC-086: The Goodyear-Welted Waxed-Flesh Field Boot Trail

Category: Fashion and Clothing Advertisements
Subcategory: Heritage Work & Hiking Boots
Concept ID: FC-086
Target Audience: Heritage boot collectors and rugged outdoor buyers aged 24–58
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Hiking steadily along a damp mossy forest trail (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` plants hand-welted waxed-flesh field boots (`@PRODUCT_REFERENCE`) firmly onto wet granite roots with rock-solid lug-sole grip.

## Creative Objective

Show heirloom stitched-down leather durability outperforming disposable glued foam boots.

## Why This Concept Works

Brass speed hooks + waxed-flesh roughout patina in damp pine forests speak directly to boot enthusiasts.

## Visual Hook

Low trail-level macro—deep commando lug soles and brass speed-hooks step solidly across damp mossy pine roots.

## Required References

- `@PERSON_REFERENCE`: Hiker's lower legs (`@PERSON_REFERENCE`) wearing heavyweight olive canvas field pants.
- `@PRODUCT_REFERENCE`: Hand-welted dark brown waxed-flesh roughout leather lace-up field boots (`@PRODUCT_REFERENCE`) with brass speed-hooks and deep Vibram commando lug soles.
- `@LOCATION_REFERENCE`: Damp mossy pine-forest dirt trail with wet granite roots (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hiker's lower legs (`@PERSON_REFERENCE`) wearing heavyweight olive canvas field pants)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Damp mossy pine-forest dirt trail with wet granite roots (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-welted dark brown waxed-flesh roughout leather lace-up field boots (`@PRODUCT_REFERENCE`) with brass speed-hooks and deep Vibram commando lug soles)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm trail-level shot as `@PRODUCT_REFERENCE` steps cleanly across wet pine needles onto a damp granite root.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the deep Vibram lug sole grips solidly as weight transfers smoothly into the next confident trail stride.

## Main Production Prompt

### A. Video Objective
Show heirloom stitched-down leather durability outperforming disposable glued foam boots.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Hiker's lower legs (`@PERSON_REFERENCE`) wearing heavyweight olive canvas field pants wearing/styling Hand-welted dark brown waxed-flesh roughout leather lace-up field boots (`@PRODUCT_REFERENCE`) with brass speed-hooks and deep Vibram commando lug soles.

### D. Environment, Physical Geography & Prop Continuity
Damp mossy pine-forest dirt trail with wet granite roots (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm low trail-level tracking slider moving alongside the stride, 24fps.

### F. Lighting
Cool crisp forest canopy daylight (5600K) catching waxed-flesh leather sheen and brass speed hooks.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm trail-level shot as `@PRODUCT_REFERENCE` steps cleanly across wet pine needles onto a damp granite root.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the deep Vibram lug sole grips solidly as weight transfers smoothly into the next confident trail stride.

### H. Audio
Crisp solid lug-sole grip on wet granite and damp pine needles with quiet forest wind. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny plastic sneakers, melting rubber soles, extra speed hooks, or distorted ankles.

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

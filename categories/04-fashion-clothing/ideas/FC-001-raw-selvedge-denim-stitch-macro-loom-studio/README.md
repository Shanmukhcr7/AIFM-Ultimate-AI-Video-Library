# FC-001: The 14oz Raw Selvedge Denim Copper-Rivet Atelier Reveal

Category: Fashion and Clothing Advertisements
Subcategory: Denim & Heritage Craft
Concept ID: FC-001
Target Audience: Denim purists, menswear buyers, and heritage craft fans aged 20–48
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit oak tailor's table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` smooths heavy 14oz indigo denim (`@PRODUCT_REFERENCE`) and turns up the clean red-line selvedge cuff beside hammered copper rivets.

## Creative Objective

Communicate heavyweight weave density and authentic shuttle-loom craftsmanship.

## Why This Concept Works

Denim enthusiasts judge quality immediately by selvedge ID thread and copper rivet weight.

## Visual Hook

Extreme macro of fingertips turning up a crisp indigo cuff—revealing a razor-clean red-line selvedge seam in warm atelier light.

## Required References

- `@PERSON_REFERENCE`: Tailor's hands (`@PERSON_REFERENCE`) with natural skin texture and rolled indigo chambray cuffs.
- `@PRODUCT_REFERENCE`: Heavyweight 14oz indigo raw selvedge denim jeans (`@PRODUCT_REFERENCE`) featuring crisp red-line selvedge cuff outseam and hammered copper pocket rivets.
- `@LOCATION_REFERENCE`: Sunlit heritage denim tailor's oak cutting table (`@LOCATION_REFERENCE`) beside brass tailor shears and folded indigo fabric bolt.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Tailor's hands (`@PERSON_REFERENCE`) with natural skin texture and rolled indigo chambray cuffs)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit heritage denim tailor's oak cutting table (`@LOCATION_REFERENCE`) beside brass tailor shears and folded indigo fabric bolt)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavyweight 14oz indigo raw selvedge denim jeans (`@PRODUCT_REFERENCE`) featuring crisp red-line selvedge cuff outseam and hammered copper pocket rivets)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm macro gliding past hammered copper rivets across crisp 14oz indigo twill weave on `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` folds the hem upward smoothly to reveal the crisp white-and-red selvedge outseam.

## Main Production Prompt

### A. Video Objective
Communicate heavyweight weave density and authentic shuttle-loom craftsmanship.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Tailor's hands (`@PERSON_REFERENCE`) with natural skin texture and rolled indigo chambray cuffs wearing/styling Heavyweight 14oz indigo raw selvedge denim jeans (`@PRODUCT_REFERENCE`) featuring crisp red-line selvedge cuff outseam and hammered copper pocket rivets.

### D. Environment, Physical Geography & Prop Continuity
Sunlit heritage denim tailor's oak cutting table (`@LOCATION_REFERENCE`) beside brass tailor shears and folded indigo fabric bolt. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime on smooth tabletop slider, 24fps, crisp indigo weave focus.

### F. Lighting
Warm 4600K morning atelier window light grazing twill weave and brushed copper.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm macro gliding past hammered copper rivets across crisp 14oz indigo twill weave on `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` folds the hem upward smoothly to reveal the crisp white-and-red selvedge outseam.

### H. Audio
Crisp stiff raw-denim fold crackle, soft palm brush on cotton twill, and quiet workshop ambiance. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid torn distressed holes, garbled leather patch text, plastic sheen, or distorted fingers.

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

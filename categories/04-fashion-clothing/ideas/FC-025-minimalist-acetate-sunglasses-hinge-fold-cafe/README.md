# FC-025: The Hand-Polished Tortoiseshell Sunglasses Five-Barrel Fold

Category: Fashion and Clothing Advertisements
Subcategory: Eyewear & Accessories
Concept ID: FC-025
Target Audience: Design-conscious eyewear buyers aged 22–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Over a sunlit travertine café table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` folds both temples of warm-tortoiseshell acetate sunglasses (`@PRODUCT_REFERENCE`) smoothly inward with crisp five-barrel resistance and sets them beside an espresso cup.

## Creative Objective

Highlight thick hand-polished cellulose acetate translucency and riveted hinge weight.

## Why This Concept Works

Watching thick translucent tortoiseshell catch warm sunbeams as five-barrel hinges fold proves optical quality.

## Visual Hook

Macro close-up of riveted five-barrel silver hinges folding smoothly shut across warm glowing tortoiseshell acetate.

## Required References

- `@PERSON_REFERENCE`: Wearer's hands (`@PERSON_REFERENCE`) wearing a clean oatmeal linen sleeve cuff.
- `@PRODUCT_REFERENCE`: Sculpted Japanese Takiron warm-tortoiseshell acetate sunglasses (`@PRODUCT_REFERENCE`) with riveted five-barrel nickel-silver hinges and bottle-green mineral glass lenses.
- `@LOCATION_REFERENCE`: Sunlit travertine outdoor café table (`@LOCATION_REFERENCE`) beside a ceramic espresso saucer.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Wearer's hands (`@PERSON_REFERENCE`) wearing a clean oatmeal linen sleeve cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit travertine outdoor café table (`@LOCATION_REFERENCE`) beside a ceramic espresso saucer)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted Japanese Takiron warm-tortoiseshell acetate sunglasses (`@PRODUCT_REFERENCE`) with riveted five-barrel nickel-silver hinges and bottle-green mineral glass lenses)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` in warm sunlight showing amber-tortoiseshell depth.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` folds both acetate temples smoothly shut and sets `@PRODUCT_REFERENCE` gently onto the travertine table.

## Main Production Prompt

### A. Video Objective
Highlight thick hand-polished cellulose acetate translucency and riveted hinge weight.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Wearer's hands (`@PERSON_REFERENCE`) wearing a clean oatmeal linen sleeve cuff wearing/styling Sculpted Japanese Takiron warm-tortoiseshell acetate sunglasses (`@PRODUCT_REFERENCE`) with riveted five-barrel nickel-silver hinges and bottle-green mineral glass lenses.

### D. Environment, Physical Geography & Prop Continuity
Sunlit travertine outdoor café table (`@LOCATION_REFERENCE`) beside a ceramic espresso saucer. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at tabletop height, 24fps, razor-thin focus on silver rivets.

### F. Lighting
Warm morning sunbeams (4600K) backlighting translucent amber-tortoiseshell acetate.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` in warm sunlight showing amber-tortoiseshell depth.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` folds both acetate temples smoothly shut and sets `@PRODUCT_REFERENCE` gently onto the travertine table.

### H. Audio
Crisp damped five-barrel metal hinge glide, soft acetate-on-stone tap, and quiet morning café ambiance. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid flimsy thin plastic frames, garbled lens corner logos, crooked temples, or distorted fingers.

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

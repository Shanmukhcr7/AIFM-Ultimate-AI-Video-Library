# FB-037: The Oven-Fresh Maple-Pecan Granola Cluster Break

Category: Food and Beverage Commercials
Subcategory: Artisan Snacks & Baking
Concept ID: FB-037
Target Audience: Home bakers and healthy-snack buyers aged 20–52
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit kitchen marble counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` breaks a golden baked slab of caramelized maple-pecan granola (`@PRODUCT_REFERENCE`) cleanly by hand into big crunchy clusters.

## Creative Objective

Show big-cluster homemade crunch rather than dusty loose oat flakes.

## Why This Concept Works

Breaking a warm golden granola slab into big crunchy clusters satisfies snack lovers instantly.

## Visual Hook

Fingertips snap a golden baked sheet of maple-pecan granola cleanly apart—creating big crunchy clusters with audible crispness.

## Required References

- `@PERSON_REFERENCE`: Baker's hands (`@PERSON_REFERENCE`) with natural skin texture over parchment paper.
- `@PRODUCT_REFERENCE`: Golden baked sheet of caramelized maple-pecan oat granola (`@PRODUCT_REFERENCE`) broken cleanly by hand into big crunchy clusters.
- `@LOCATION_REFERENCE`: Sunlit kitchen marble counter (`@LOCATION_REFERENCE`) in warm morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Baker's hands (`@PERSON_REFERENCE`) with natural skin texture over parchment paper)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit kitchen marble counter (`@LOCATION_REFERENCE`) in warm morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Golden baked sheet of caramelized maple-pecan oat granola (`@PRODUCT_REFERENCE`) broken cleanly by hand into big crunchy clusters)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of the toasted golden sheet of `@PRODUCT_REFERENCE` resting on crisp parchment.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` snaps the golden slab cleanly into big crunchy clusters.

## Main Production Prompt

### A. Video Objective
Show big-cluster homemade crunch rather than dusty loose oat flakes.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Baker's hands (`@PERSON_REFERENCE`) with natural skin texture over parchment paper preparing/serving Golden baked sheet of caramelized maple-pecan oat granola (`@PRODUCT_REFERENCE`) broken cleanly by hand into big crunchy clusters.

### D. Environment, Physical Geography & Prop Continuity
Sunlit kitchen marble counter (`@LOCATION_REFERENCE`) in warm morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked above parchment paper, 24fps.

### F. Lighting
Warm crisp morning kitchen sunlight (4800K) catching golden toasted pecans and oats.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of the toasted golden sheet of `@PRODUCT_REFERENCE` resting on crisp parchment.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` snaps the golden slab cleanly into big crunchy clusters.

### H. Audio
Crisp unmistakable caramelized oat-and-pecan snap-crunch and quiet morning kitchen stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid burnt black charcoal crumbs, dusty loose powder, garbled oven logos, or distorted fingers.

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

- **Formula:** `[CHARACTER/DISH SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking appetizing food texture, crust/liquid viscosity, and tableware geometry before video generation prevents morphing artifacts.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 8 seconds
- **Camera Motion:** Locked macro tripod or smooth tabletop slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the food/character and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal menu variations for instant visual consistency.
- Add menu typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form culinary ASMR & specialty food commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

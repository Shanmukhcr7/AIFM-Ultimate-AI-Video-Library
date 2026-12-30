# FC-068: The Matte-Olive Chelsea Rain Boot Puddle Stride

Category: Fashion and Clothing Advertisements
Subcategory: All-Weather Footwear
Concept ID: FC-068
Target Audience: Rainy-city commuters and festival/garden buyers aged 20–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Striding briskly down a rain-slicked city sidewalk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` steps boldly straight through a clear curb puddle wearing matte-olive vulcanized rubber Chelsea boots (`@PRODUCT_REFERENCE`).

## Creative Objective

Showcase sleek architectural rainwear styling replacing clunky yellow wellies.

## Why This Concept Works

Stepping boldly through a clear puddle in matte-olive Chelsea boots proves waterproof function in one second.

## Visual Hook

Low puddle-level tracking shot—a matte-olive natural-rubber Chelsea boot splashes cleanly through a city curb puddle with zero soggy socks.

## Required References

- `@PERSON_REFERENCE`: Commuter's lower legs (`@PERSON_REFERENCE`) wearing rolled raw indigo denim and dark trench coat hem.
- `@PRODUCT_REFERENCE`: Sculpted matte-olive vulcanized natural-rubber Chelsea rain boot (`@PRODUCT_REFERENCE`) with black neoprene gussets and woven heel pull-tab.
- `@LOCATION_REFERENCE`: Rain-slicked city granite sidewalk with shallow clear rainwater puddles (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Commuter's lower legs (`@PERSON_REFERENCE`) wearing rolled raw indigo denim and dark trench coat hem)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Rain-slicked city granite sidewalk with shallow clear rainwater puddles (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted matte-olive vulcanized natural-rubber Chelsea rain boot (`@PRODUCT_REFERENCE`) with black neoprene gussets and woven heel pull-tab)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm shot as `@PRODUCT_REFERENCE` approaches a clear sidewalk puddle beneath rolled indigo denim.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the lug sole plants firmly in the shallow puddle, throwing clean crystal droplets outward before striding smoothly on.

## Main Production Prompt

### A. Video Objective
Showcase sleek architectural rainwear styling replacing clunky yellow wellies.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Commuter's lower legs (`@PERSON_REFERENCE`) wearing rolled raw indigo denim and dark trench coat hem wearing/styling Sculpted matte-olive vulcanized natural-rubber Chelsea rain boot (`@PRODUCT_REFERENCE`) with black neoprene gussets and woven heel pull-tab.

### D. Environment, Physical Geography & Prop Continuity
Rain-slicked city granite sidewalk with shallow clear rainwater puddles (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm low curb-level tracking pan locked on the splash, 24fps.

### F. Lighting
Cool overcast rainy city daylight (6000K) catching matte rubber sheen and crisp water splash droplets.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm shot as `@PRODUCT_REFERENCE` approaches a clear sidewalk puddle beneath rolled indigo denim.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the lug sole plants firmly in the shallow puddle, throwing clean crystal droplets outward before striding smoothly on.

### H. Audio
Crisp satisfying shallow puddle boot splash, steady rain patter, and subtle wet trench-coat swish. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid glossy neon plastic wellies, muddy ink splatters, extra feet, or distorted denim cuffs.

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

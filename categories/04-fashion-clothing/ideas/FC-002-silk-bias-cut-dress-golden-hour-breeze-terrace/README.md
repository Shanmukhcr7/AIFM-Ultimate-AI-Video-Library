# FC-002: The Champagne Silk Bias-Cut Dress Rooftop Breeze

Category: Fashion and Clothing Advertisements
Subcategory: Womenswear & Evening Drape
Concept ID: FC-002
Target Audience: Eveningwear shoppers and minimalist fashion buyers aged 22–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking calmly across a golden-hour limestone terrace (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` turns gracefully in a bias-cut champagne silk dress (`@PRODUCT_REFERENCE`), letting coastal evening breeze catch its fluid hem.

## Creative Objective

Showcase natural bias-cut fabric drape and liquid silk light reflection.

## Why This Concept Works

Real wind-driven silk ripple communicates garment cut and fabric weight instantaneously.

## Visual Hook

Liquid champagne silk catches warm golden sunset light—rippling effortlessly in slow coastal breeze with zero stiff creases.

## Required References

- `@PERSON_REFERENCE`: Fashion model (`@PERSON_REFERENCE`) with sleek low bun hairstyle walking barefoot on warm limestone.
- `@PRODUCT_REFERENCE`: Fluid bias-cut champagne liquid-silk midi slip dress (`@PRODUCT_REFERENCE`) with delicate spaghetti straps and natural matte-satin luster.
- `@LOCATION_REFERENCE`: Sunlit Mediterranean limestone rooftop terrace at golden hour (`@LOCATION_REFERENCE`) overlooking calm distant sea.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Fashion model (`@PERSON_REFERENCE`) with sleek low bun hairstyle walking barefoot on warm limestone)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Mediterranean limestone rooftop terrace at golden hour (`@LOCATION_REFERENCE`) overlooking calm distant sea)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Fluid bias-cut champagne liquid-silk midi slip dress (`@PRODUCT_REFERENCE`) with delicate spaghetti straps and natural matte-satin luster)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm arc as `@PERSON_REFERENCE` walks calmly forward across warm limestone while the champagne silk skirt of `@PRODUCT_REFERENCE` sways fluidly.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses near the stone parapet and turns smoothly toward the golden horizon as evening breeze ripples the hem.

## Main Production Prompt

### A. Video Objective
Showcase natural bias-cut fabric drape and liquid silk light reflection.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Fashion model (`@PERSON_REFERENCE`) with sleek low bun hairstyle walking barefoot on warm limestone wearing/styling Fluid bias-cut champagne liquid-silk midi slip dress (`@PRODUCT_REFERENCE`) with delicate spaghetti straps and natural matte-satin luster.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Mediterranean limestone rooftop terrace at golden hour (`@LOCATION_REFERENCE`) overlooking calm distant sea. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking arc orbiting gently around the model's silhouette, 24fps.

### F. Lighting
Warm 3900K golden sunset rim light illuminating translucent silk sheen against cool stone.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm arc as `@PERSON_REFERENCE` walks calmly forward across warm limestone while the champagne silk skirt of `@PRODUCT_REFERENCE` sways fluidly.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses near the stone parapet and turns smoothly toward the golden horizon as evening breeze ripples the hem.

### H. Audio
Soft silk fabric whisper in gentle coastal breeze and quiet distant sea wash. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid stiff plastic tarp dress, flickering fabric pattern, extra arms, or distorted face.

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

# FC-058: The Open-Weave Ecru Cotton-Silk Knit Polo Café

Category: Fashion and Clothing Advertisements
Subcategory: Smart-Casual Menswear
Concept ID: FC-058
Target Audience: Resort & smart-casual menswear buyers aged 24–52
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Seated at a sunlit harbor café table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` relaxes effortlessly in an open-weave ecru cotton-silk Johnny-collar knit polo (`@PRODUCT_REFERENCE`), adjusting the ribbed sleeve cuff lightly.

## Creative Objective

Show breathable summer knitwear sophistication replacing ordinary cotton piqué polos.

## Why This Concept Works

Open-weave Johnny-collar knits have become the signature Riviera smart-casual silhouette.

## Visual Hook

Warm coastal sunbeams catch open-weave ecru cotton-silk texture as a man adjusts his clean Johnny-collar knit polo.

## Required References

- `@PERSON_REFERENCE`: Man (`@PERSON_REFERENCE`) wearing tailored tobacco linen trousers and tortoise sunglasses.
- `@PRODUCT_REFERENCE`: Breathable open-weave ecru cotton-silk short-sleeve Johnny-collar knit polo (`@PRODUCT_REFERENCE`) with clean ribbed cuffs and zero buttons.
- `@LOCATION_REFERENCE`: Sunlit outdoor Riviera café wrought-iron bistro table (`@LOCATION_REFERENCE`) overlooking blurred harbor boats.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Man (`@PERSON_REFERENCE`) wearing tailored tobacco linen trousers and tortoise sunglasses)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit outdoor Riviera café wrought-iron bistro table (`@LOCATION_REFERENCE`) overlooking blurred harbor boats)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Breathable open-weave ecru cotton-silk short-sleeve Johnny-collar knit polo (`@PRODUCT_REFERENCE`) with clean ribbed cuffs and zero buttons)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm medium shot framing `@PERSON_REFERENCE` seated comfortably at the café table wearing `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smooths the open Johnny collar lightly and lifts an espresso cup calmly.

## Main Production Prompt

### A. Video Objective
Show breathable summer knitwear sophistication replacing ordinary cotton piqué polos.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Man (`@PERSON_REFERENCE`) wearing tailored tobacco linen trousers and tortoise sunglasses wearing/styling Breathable open-weave ecru cotton-silk short-sleeve Johnny-collar knit polo (`@PRODUCT_REFERENCE`) with clean ribbed cuffs and zero buttons.

### D. Environment, Physical Geography & Prop Continuity
Sunlit outdoor Riviera café wrought-iron bistro table (`@LOCATION_REFERENCE`) overlooking blurred harbor boats. Fixed spatial positions throughout.

### E. Cinematography
50mm portrait cinema lens across the café table, 24fps, soft harbor bokeh.

### F. Lighting
Warm afternoon Mediterranean sunlight (4600K) grazing open-weave knit texture.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm medium shot framing `@PERSON_REFERENCE` seated comfortably at the café table wearing `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smooths the open Johnny collar lightly and lifts an espresso cup calmly.

### H. Audio
Soft knit fabric brush, gentle ceramic cup clink, and peaceful harbor breeze. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cheap thin t-shirt fabric, extra collar buttons, garbled café menu text, or distorted fingers.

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

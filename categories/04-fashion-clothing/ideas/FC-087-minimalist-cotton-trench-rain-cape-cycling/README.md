# FC-087: The Matte-Slate Cycling Rain Poncho City Drizzle

Category: Fashion and Clothing Advertisements
Subcategory: Urban Commuter Rainwear
Concept ID: FC-087
Target Audience: Urban bike commuters and Scandi-design buyers aged 22–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Pedaling calmly down a rain-slicked city bike lane (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` stays completely dry beneath an architectural matte-slate commuter cape (`@PRODUCT_REFERENCE`) whose welded seams shed rain cleanly.

## Creative Objective

Showcase chic Scandinavian rain-commute design replacing sweaty plastic ponchos.

## Why This Concept Works

Urban bike commuters love clean matte-slate rainwear that drapes properly over handlebars.

## Visual Hook

Raindrops bead cleanly off a sleek architectural matte-slate cycling cape gliding effortlessly down a wet city bike lane.

## Required References

- `@PERSON_REFERENCE`: Urban cyclist (`@PERSON_REFERENCE`) wearing a clean commuter helmet riding a matte-black city bike.
- `@PRODUCT_REFERENCE`: Architectural matte-slate waterproof PU commuter cycling cape (`@PRODUCT_REFERENCE`) with welded seams, peaked storm hood, and internal handlebar hand-loops.
- `@LOCATION_REFERENCE`: Rain-slicked Copenhagen-style bike lane (`@LOCATION_REFERENCE`) lined with brick townhouses and autumn trees.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Urban cyclist (`@PERSON_REFERENCE`) wearing a clean commuter helmet riding a matte-black city bike)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Rain-slicked Copenhagen-style bike lane (`@LOCATION_REFERENCE`) lined with brick townhouses and autumn trees)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Architectural matte-slate waterproof PU commuter cycling cape (`@PRODUCT_REFERENCE`) with welded seams, peaked storm hood, and internal handlebar hand-loops)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm side-tracking shot as `@PERSON_REFERENCE` pedals steadily through light city drizzle wearing `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera arcs slightly forward framing the peaked storm hood and dry handlebar coverage cleanly.

## Main Production Prompt

### A. Video Objective
Showcase chic Scandinavian rain-commute design replacing sweaty plastic ponchos.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Urban cyclist (`@PERSON_REFERENCE`) wearing a clean commuter helmet riding a matte-black city bike wearing/styling Architectural matte-slate waterproof PU commuter cycling cape (`@PRODUCT_REFERENCE`) with welded seams, peaked storm hood, and internal handlebar hand-loops.

### D. Environment, Physical Geography & Prop Continuity
Rain-slicked Copenhagen-style bike lane (`@LOCATION_REFERENCE`) lined with brick townhouses and autumn trees. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking smoothly alongside the commuter, 24fps.

### F. Lighting
Cool overcast rainy city daylight (6000K) catching fine raindrops on smooth matte-slate PU.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm side-tracking shot as `@PERSON_REFERENCE` pedals steadily through light city drizzle wearing `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera arcs slightly forward framing the peaked storm hood and dry handlebar coverage cleanly.

### H. Audio
Soft bicycle tire hiss on wet asphalt, gentle steady rain patter on matte waterproof cape, and quiet city ambiance. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid flapping clear plastic trash-bag poncho, crooked bike wheels, garbled street signs, or distorted rider.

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

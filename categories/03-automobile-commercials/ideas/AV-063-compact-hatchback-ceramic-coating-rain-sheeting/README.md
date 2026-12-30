# AV-063: The Ceramic-Coated Dark Blue Coupe Hydrophobic Hose Rinse

Category: Automobile and Vehicle Commercials
Subcategory: Auto Detailing & Protection
Concept ID: AV-063
Target Audience: Car detailers, enthusiasts, and new-car owners aged 20–50
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a bright concrete detailing bay (`@LOCATION_REFERENCE`), a gentle stream of clear rinse water sweeps across a ceramic-coated midnight-blue hood (`@PRODUCT_REFERENCE`), beading and sheeting off cleanly in seconds.

## Creative Objective

Provide mesmerizing visual proof of hydrophobic ceramic paint protection.

## Why This Concept Works

Water sheeting cleanly off mirror-gloss paint is one of the highest-retention visual hooks in auto detailing.

## Visual Hook

Clear studio rinse water hits a mirror-gloss midnight-blue hood—instantly sheeting off in crisp silver beads leaving dry paint behind.

## Required References

- `@PRODUCT_REFERENCE`: Mirror-gloss deep-midnight-blue sports coupe hood (`@PRODUCT_REFERENCE`) treated with ultra-hydrophobic ceramic coating.
- `@LOCATION_REFERENCE`: Clean sunlit modern concrete detailing bay (`@LOCATION_REFERENCE`) with soft overhead studio light strips.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean sunlit modern concrete detailing bay (`@LOCATION_REFERENCE`) with soft overhead studio light strips)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Mirror-gloss deep-midnight-blue sports coupe hood (`@PRODUCT_REFERENCE`) treated with ultra-hydrophobic ceramic coating)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm angle across `@PRODUCT_REFERENCE` as a gentle sheet of clear water cascades smoothly down the curved fender and hood.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the water pulls back cleanly in tight uniform silver beads leaving an untouched mirror reflection.

## Main Production Prompt

### A. Video Objective
Provide mesmerizing visual proof of hydrophobic ceramic paint protection.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Mirror-gloss deep-midnight-blue sports coupe hood (`@PRODUCT_REFERENCE`) treated with ultra-hydrophobic ceramic coating.

### D. Environment, Physical Geography & Prop Continuity
Clean sunlit modern concrete detailing bay (`@LOCATION_REFERENCE`) with soft overhead studio light strips. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime angled low across the curved hood reflection, 24fps.

### F. Lighting
Crisp overhead detailing strip lights (5600K) reflecting razor-sharp lines across wet midnight-blue clearcoat.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm angle across `@PRODUCT_REFERENCE` as a gentle sheet of clear water cascades smoothly down the curved fender and hood.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the water pulls back cleanly in tight uniform silver beads leaving an untouched mirror reflection.

### H. Audio
Crisp gentle flowing water sheet sound and quiet detailing bay room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid soapy white foam hiding paint, dull matte blotches, crooked hood seams, or plastic toy reflections.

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

- **Formula:** `[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and vehicle warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod, tracking rig, or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/vehicle and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & automotive commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

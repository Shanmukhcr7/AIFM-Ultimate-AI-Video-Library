# FC-013: The Matte-Sage Sculpted Activewear Morning Studio Flow

Category: Fashion and Clothing Advertisements
Subcategory: Activewear & Athleisure
Concept ID: FC-013
Target Audience: Pilates/yoga practitioners and athleisure shoppers aged 20–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a cork mat inside a sunlit oak movement loft (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` moves gracefully from a standing side-bend into a controlled overhead stretch wearing a matte-sage seamless activewear set (`@PRODUCT_REFERENCE`).

## Creative Objective

Prove opaque matte second-skin stretch, waistband stay-put fit, and natural breathability.

## Why This Concept Works

Graceful slow movement in warm morning light proves fabric compression and zero waistband roll visually.

## Visual Hook

Morning sunbeams glide across matte-sage second-skin activewear during a seamless, squat-proof overhead stretch.

## Required References

- `@PERSON_REFERENCE`: Pilates instructor (`@PERSON_REFERENCE`) with sleek low ponytail moving barefoot on a cork mat.
- `@PRODUCT_REFERENCE`: Seamless matte-sage second-skin performance activewear set (`@PRODUCT_REFERENCE`) with clean high-rise waistband and zero distracting logos.
- `@LOCATION_REFERENCE`: Sunlit minimalist pale-oak Pilates & movement loft (`@LOCATION_REFERENCE`) with sheer linen curtains and tall plants.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Pilates instructor (`@PERSON_REFERENCE`) with sleek low ponytail moving barefoot on a cork mat)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist pale-oak Pilates & movement loft (`@LOCATION_REFERENCE`) with sheer linen curtains and tall plants)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Seamless matte-sage second-skin performance activewear set (`@PRODUCT_REFERENCE`) with clean high-rise waistband and zero distracting logos)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm lateral glide as `@PERSON_REFERENCE` reaches upward into a slow, controlled overhead stretch in `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` flows smoothly into a balanced side lunge on the cork mat with the high-rise waistband staying completely flat.

## Main Production Prompt

### A. Video Objective
Prove opaque matte second-skin stretch, waistband stay-put fit, and natural breathability.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Pilates instructor (`@PERSON_REFERENCE`) with sleek low ponytail moving barefoot on a cork mat wearing/styling Seamless matte-sage second-skin performance activewear set (`@PRODUCT_REFERENCE`) with clean high-rise waistband and zero distracting logos.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist pale-oak Pilates & movement loft (`@LOCATION_REFERENCE`) with sheer linen curtains and tall plants. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens on gentle lateral slider, 24fps, calm rhythmic pacing.

### F. Lighting
Warm morning window sunbeams (4900K) diffused softly through sheer white linen curtains.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm lateral glide as `@PERSON_REFERENCE` reaches upward into a slow, controlled overhead stretch in `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` flows smoothly into a balanced side lunge on the cork mat with the high-rise waistband staying completely flat.

### H. Audio
Soft barefoot contact on cork mat, calm steady breathing, and peaceful morning loft stillness. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny plastic spandex glare, rolling waistbands, distorted limb proportions, or garbled mat logos.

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

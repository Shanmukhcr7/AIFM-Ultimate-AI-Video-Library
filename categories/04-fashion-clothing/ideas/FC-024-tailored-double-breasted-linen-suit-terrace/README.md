# FC-024: The Sand Double-Breasted Linen Suit Riviera Walk

Category: Fashion and Clothing Advertisements
Subcategory: Summer Tailoring & Menswear
Concept ID: FC-024
Target Audience: Destination wedding guests and summer tailoring buyers aged 25–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Strolling calmly beneath sunlit coastal limestone arches (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` wears an unstructured sand double-breasted linen suit (`@PRODUCT_REFERENCE`), fastening one horn anchor button smoothly as sea breeze stirs the hem.

## Creative Objective

Showcase relaxed unstructured summer tailoring with zero stiff canvas bulk.

## Why This Concept Works

Softly rumpled natural linen moving in Mediterranean archways defines effortless summer elegance.

## Visual Hook

Unstructured sand linen moves effortlessly through sunlit limestone arches—tailoring that breathes like a summer shirt.

## Required References

- `@PERSON_REFERENCE`: Gentleman (`@PERSON_REFERENCE`) wearing an open-collar crisp white shirt and dark espresso suede loafers.
- `@PRODUCT_REFERENCE`: Unstructured sand-beige double-breasted Italian linen suit (`@PRODUCT_REFERENCE`) with horn buttons and softly draped wide lapels.
- `@LOCATION_REFERENCE`: Sunlit Amalfi-style limestone coastal arcade walkway (`@LOCATION_REFERENCE`) overlooking calm blue afternoon sea.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Gentleman (`@PERSON_REFERENCE`) wearing an open-collar crisp white shirt and dark espresso suede loafers)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Amalfi-style limestone coastal arcade walkway (`@LOCATION_REFERENCE`) overlooking calm blue afternoon sea)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Unstructured sand-beige double-breasted Italian linen suit (`@PRODUCT_REFERENCE`) with horn buttons and softly draped wide lapels)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` walks calmly through sunlit limestone arches wearing `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses beside the sea balustrade and buttons the central horn anchor button smoothly.

## Main Production Prompt

### A. Video Objective
Showcase relaxed unstructured summer tailoring with zero stiff canvas bulk.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Gentleman (`@PERSON_REFERENCE`) wearing an open-collar crisp white shirt and dark espresso suede loafers wearing/styling Unstructured sand-beige double-breasted Italian linen suit (`@PRODUCT_REFERENCE`) with horn buttons and softly draped wide lapels.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Amalfi-style limestone coastal arcade walkway (`@LOCATION_REFERENCE`) overlooking calm blue afternoon sea. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking backward smoothly down the arched colonnade, 24fps.

### F. Lighting
Warm afternoon Mediterranean sunlight (4600K) bouncing softly off pale limestone arches.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` walks calmly through sunlit limestone arches wearing `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses beside the sea balustrade and buttons the central horn anchor button smoothly.

### H. Audio
Soft airy linen jacket rustle, crisp leather-sole footsteps on limestone, and gentle distant sea surf. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny stiff polyester suit, melted buttons, extra lapels, or distorted face.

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

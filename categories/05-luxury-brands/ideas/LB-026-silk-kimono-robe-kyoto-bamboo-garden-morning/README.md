# LB-026: The Hand-Dyed Charcoal Silk Haori Kyoto Veranda

Category: Luxury Brand Commercials
Subcategory: Artisanal Heritage & Resort
Concept ID: LB-026
Target Audience: Design travelers and luxury textile connoisseurs aged 26–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Stepping softly onto a cedar engawa veranda (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` adjusts the wide sleeve of a hand-dyed charcoal Kyoto chirimen silk haori (`@PRODUCT_REFERENCE`) while gazing out over misty green bamboo.

## Creative Objective

Showcase subtle matte-crepe chirimen silk texture and tranquil Kyoto architectural harmony.

## Why This Concept Works

Charcoal chirimen silk framed by cedar wood and misty moss gardens radiates quiet cultural luxury.

## Visual Hook

Morning mist drifts across a cedar engawa veranda as hand-dyed charcoal chirimen silk catches quiet garden light.

## Required References

- `@PERSON_REFERENCE`: Guest (`@PERSON_REFERENCE`) wearing a clean minimalist ivory linen lounge tunic underneath.
- `@PRODUCT_REFERENCE`: Hand-dyed charcoal-slate Kyoto silk chirimen haori jacket (`@PRODUCT_REFERENCE`) with subtle tonal woven crest and crisp wide sleeves.
- `@LOCATION_REFERENCE`: Serene Kyoto-style cedar wooden engawa veranda (`@LOCATION_REFERENCE`) overlooking misty morning moss and bamboo garden.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Guest (`@PERSON_REFERENCE`) wearing a clean minimalist ivory linen lounge tunic underneath)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Serene Kyoto-style cedar wooden engawa veranda (`@LOCATION_REFERENCE`) overlooking misty morning moss and bamboo garden)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-dyed charcoal-slate Kyoto silk chirimen haori jacket (`@PRODUCT_REFERENCE`) with subtle tonal woven crest and crisp wide sleeves)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm side-tracking shot as `@PERSON_REFERENCE` steps calmly onto the cedar veranda wearing `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently overlooking the misty moss garden as the wide charcoal silk sleeve settles.

## Main Production Prompt

### A. Video Objective
Showcase subtle matte-crepe chirimen silk texture and tranquil Kyoto architectural harmony.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Guest (`@PERSON_REFERENCE`) wearing a clean minimalist ivory linen lounge tunic underneath interacting gracefully with Hand-dyed charcoal-slate Kyoto silk chirimen haori jacket (`@PRODUCT_REFERENCE`) with subtle tonal woven crest and crisp wide sleeves.

### D. Environment, Physical Geography & Prop Continuity
Serene Kyoto-style cedar wooden engawa veranda (`@LOCATION_REFERENCE`) overlooking misty morning moss and bamboo garden. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens gliding gently along the cedar veranda, 24fps.

### F. Lighting
Soft cool overcast Kyoto morning mist (5500K) grazing pebbled chirimen silk weave.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm side-tracking shot as `@PERSON_REFERENCE` steps calmly onto the cedar veranda wearing `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently overlooking the misty moss garden as the wide charcoal silk sleeve settles.

### H. Audio
Soft crepe-silk sleeve whisper, gentle barefoot steps on polished cedar wood, and distant morning bamboo breeze. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid gaudy neon tourist-kimono prints, garbled Japanese kanji text, extra sleeves, or distorted face.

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
- **Why separate sheets first?** Locking fine materials (gold, crystal, cashmere, bridle leather) and architectural light before video generation prevents texture shimmer.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Ultra-smooth motorized slider or stabilized gimbal
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across maison campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form quiet-luxury & heritage maison commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

# BS-014: The Whipped Shea & Brown-Sugar Body Polish

Category: Beauty and Skincare Advertisements
Subcategory: Bodycare & Bath Rituals
Concept ID: BS-014
Target Audience: Self-care & bodycare shoppers aged 20–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit travertine shower (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` massages golden whipped sugar-and-shea body polish (`@PRODUCT_REFERENCE`) gently over her damp forearm and rinses it cleanly under clear warm water.

## Creative Objective

Show gentle non-scratchy exfoliation leaving nourishing satin sheen.

## Why This Concept Works

Shower-steam texture rinses prove zero greasy tub residue while looking deeply restorative.

## Visual Hook

Warm shower mist swirls as golden brown-sugar & shea polish buffs wet skin—then melts cleanly away leaving dewy satin glow.

## Required References

- `@PERSON_REFERENCE`: Woman's hand & forearm (`@PERSON_REFERENCE`) with natural skin texture in warm bath light.
- `@PRODUCT_REFERENCE`: Velvety whipped golden-brown organic cane-sugar & shea-butter body scrub (`@PRODUCT_REFERENCE`) scooped onto wet skin and rinsed silky clean.
- `@LOCATION_REFERENCE`: Warm sunlit travertine rain-shower ledge (`@LOCATION_REFERENCE`) with soft morning steam.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman's hand & forearm (`@PERSON_REFERENCE`) with natural skin texture in warm bath light)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit travertine rain-shower ledge (`@LOCATION_REFERENCE`) with soft morning steam)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Velvety whipped golden-brown organic cane-sugar & shea-butter body scrub (`@PRODUCT_REFERENCE`) scooped onto wet skin and rinsed silky clean)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` massages golden granular sugar polish (`@PRODUCT_REFERENCE`) in gentle circles on her damp forearm.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, clear warm shower water cascades smoothly over her arm, rinsing grains clean to reveal luminous dewy skin.

## Main Production Prompt

### A. Video Objective
Show gentle non-scratchy exfoliation leaving nourishing satin sheen.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman's hand & forearm (`@PERSON_REFERENCE`) with natural skin texture in warm bath light applying/demonstrating Velvety whipped golden-brown organic cane-sugar & shea-butter body scrub (`@PRODUCT_REFERENCE`) scooped onto wet skin and rinsed silky clean.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit travertine rain-shower ledge (`@LOCATION_REFERENCE`) with soft morning steam. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at forearm height, 24fps, crisp water rinse focus.

### F. Lighting
Warm morning spa window light (4700K) illuminating fine shower steam and dewy skin sheen.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` massages golden granular sugar polish (`@PRODUCT_REFERENCE`) in gentle circles on her damp forearm.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, clear warm shower water cascades smoothly over her arm, rinsing grains clean to reveal luminous dewy skin.

### H. Audio
Soft gentle sugar-crystal exfoliation brush followed by soothing clear shower rinse sound. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh red scratched skin, chunky gravel rocks, garbled tub jar labels, or distorted fingers.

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

- **Formula:** `[CHARACTER/PRODUCT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking natural skin texture, pore detail, and packaging geometry before video generation prevents plastic skin smoothing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked macro tripod or smooth precision slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/product and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form clean-beauty & skincare commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

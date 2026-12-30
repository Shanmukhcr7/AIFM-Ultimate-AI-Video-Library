# JW-095: The 24K Pure Gold Lakshmi Coin & Brass Diya Festive Glow

Category: Jewellery Advertisements
Subcategory: Heritage & Gold Craft
Concept ID: JW-095
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Festive Diwali/Dhanteras bullion & jewelry buyers aged 24–65
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Beside fresh orange marigold petals and a glowing brass diya (`@LOCATION_REFERENCE`), a mirror-proof 24K pure gold coin (`@PRODUCT_REFERENCE`) gleams richly inside crimson velvet.

## Visual Hook

Warm brass diya flame dances across mirror-proof 24K pure minted gold—framing auspicious Dhanteras brilliance.

## Creative Objective

Sell auspicious festive 24K gold gifting with cultural warmth.

## Why This Concept Works

Dancing diya flames reflecting off 24K minted gold coins resonate deeply during Diwali.

## Required References

- `@PRODUCT_REFERENCE` (required): Mirror-proof minted 24K pure gold Lakshmi coin (`@PRODUCT_REFERENCE`) resting in a crimson velvet case beside a glowing brass diya flame
- `@LOCATION_REFERENCE` (required): Warm teakwood festive altar (`@LOCATION_REFERENCE`) scattered with fresh orange marigold petals
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm teakwood festive altar (`@LOCATION_REFERENCE`) scattered with fresh orange marigold petals)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Mirror-proof minted 24K pure gold Lakshmi coin (`@PRODUCT_REFERENCE`) resting in a crimson velvet case beside a glowing brass diya flame)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–4s):
Duration: 4 seconds.
0–4s: Smooth 85mm close-up past glowing brass diya flame and fresh marigold petals (`@LOCATION_REFERENCE`).

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, mirror-proof 24K `@PRODUCT_REFERENCE` gleams deep amber-gold inside crimson velvet.

## Main Production Prompt

### A. Video Objective
Sell auspicious festive 24K gold gifting with cultural warmth.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Mirror-proof minted 24K pure gold Lakshmi coin (`@PRODUCT_REFERENCE`) resting in a crimson velvet case beside a glowing brass diya flame.

### D. Environment, Physical Geography & Prop Continuity
Warm teakwood festive altar (`@LOCATION_REFERENCE`) scattered with fresh orange marigold petals. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm macro prime gliding gently past glowing diya flame toward minted gold coin, 24fps.

### F. Lighting
Warm 2900K flickering brass diya glow reflecting brilliantly off 24K mirror gold.

### G. Motion, Physics & Action Timing
0–4s: Smooth 85mm close-up past glowing brass diya flame and fresh marigold petals (`@LOCATION_REFERENCE`). 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, mirror-proof 24K `@PRODUCT_REFERENCE` gleams deep amber-gold inside crimson velvet.

### H. Audio
Hushed serene festive evening stillness and gentle flame whisper. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid cheap dull brass tokens, garbled unreadable coin gibberish, plastic flowers, or flickering velvet.

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 4s / 4s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

## How to Generate

1. Generate or stage `@LOCATION_REFERENCE` first using [location-sheet.md](prompts/location/location-sheet.md) with zero people or hero clutter.
2. Generate `@PRODUCT_REFERENCE` / talent sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
3. Run [scene-01.md](prompts/scenes/scene-01.md) using Image-to-Video / Reference-to-Video.
4. Export the crisp last frame of Scene 1 as `@PREVIOUS_SCENE_LAST_FRAME` and run [scene-02.md](prompts/scenes/scene-02.md).
5. Always obtain explicit written consent before using any real person's likeness or cloned voice (`@PERSON_REFERENCE` / `@VOICE_REFERENCE`).

## Prompt Engineering Breakdown

- **Reference Separation:** Locking `@LOCATION_REFERENCE` independently from `@PRODUCT_REFERENCE` prevents set geometry from warping when camera movement begins.
- **Last-Frame Chaining:** `@PREVIOUS_SCENE_LAST_FRAME` eliminates jarring exposure jumps between Scene 1 and Scene 2.
- **Raw Audio Discipline:** Explicit foley and ambient room tone prevent synthetic stock-music hallucinations.

## Common Mistakes

- Overcrowding the first prompt with multiple camera moves at once.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` when transitioning to Scene 2, causing lighting or prop drift.
- Leaving negative constraints generic instead of targeting category-specific failure modes.

## Improvement Tips

- If motion feels rushed, trim secondary background action and emphasize 24fps 180-degree shutter smoothness.
- If texture softens on the hero subject, tighten the lens focal length description and anchor with a cleaner keyframe still.

## Research References

- Inspired by 2026 Dhanteras Diwali 24K gold coin diya Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

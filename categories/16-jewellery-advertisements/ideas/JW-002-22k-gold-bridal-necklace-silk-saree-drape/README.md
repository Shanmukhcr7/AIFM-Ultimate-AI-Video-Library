# JW-002: The Heritage 22K Gold Temple Necklace Silk Drape

Category: Jewellery Advertisements
Subcategory: Heritage & Gold Craft
Concept ID: JW-002
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: South Asian bridal families and heritage gold buyers aged 22–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Over deep crimson Kanjeevaram silk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` gently settles a handcrafted 22K gold temple necklace (`@PRODUCT_REFERENCE`) studded with rubies and pearls.

## Visual Hook

Gloved hands lower intricately carved 22K antique temple gold gently onto crimson Kanjeevaram silk—gleaming in warm lantern light.

## Creative Objective

Celebrate heirloom Indian goldsmithing and bridal grandeur.

## Why This Concept Works

22K antique gold resting on rich crimson Kanjeevaram silk radiates regal heritage.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Artisan jeweler's gloved hands (`@PERSON_REFERENCE`) gently laying an intricate gold necklace onto silk
- `@PRODUCT_REFERENCE` (required): Handcrafted antique-finish 22K gold temple choker (`@PRODUCT_REFERENCE`) set with cabochon rubies and tiny freshwater pearls
- `@LOCATION_REFERENCE` (required): Deep crimson Kanjeevaram silk cloth draped over warm teakwood bench (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Artisan jeweler's gloved hands (`@PERSON_REFERENCE`) gently laying an intricate gold necklace onto silk)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Deep crimson Kanjeevaram silk cloth draped over warm teakwood bench (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Handcrafted antique-finish 22K gold temple choker (`@PRODUCT_REFERENCE`) set with cabochon rubies and tiny freshwater pearls)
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
0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` lowers `@PRODUCT_REFERENCE` gently onto deep crimson silk.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, slow lateral glide reveals intricate carved deity motifs, cabochon rubies, and tiny pearl drops.

## Main Production Prompt

### A. Video Objective
Celebrate heirloom Indian goldsmithing and bridal grandeur.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Artisan jeweler's gloved hands (`@PERSON_REFERENCE`) gently laying an intricate gold necklace onto silk. Handcrafted antique-finish 22K gold temple choker (`@PRODUCT_REFERENCE`) set with cabochon rubies and tiny freshwater pearls.

### D. Environment, Physical Geography & Prop Continuity
Deep crimson Kanjeevaram silk cloth draped over warm teakwood bench (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm macro prime gliding smoothly over carved gold motifs, 24fps.

### F. Lighting
Warm 3600K directional goldsmith light gleaming richly off matte antique gold and pearls.

### G. Motion, Physics & Action Timing
0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` lowers `@PRODUCT_REFERENCE` gently onto deep crimson silk. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, slow lateral glide reveals intricate carved deity motifs, cabochon rubies, and tiny pearl drops.

### H. Audio
Soft delicate gold-bead rustle against pure silk. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid bright yellow fake brass spray-paint, plastic beads, garbled shop logos, or distorted fingers.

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

- Inspired by 2026 Indian 22K bridal temple gold silk Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

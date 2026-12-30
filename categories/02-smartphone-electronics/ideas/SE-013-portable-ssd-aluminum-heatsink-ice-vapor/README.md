# SE-013: The Ribbed Aluminum Portable SSD Ice-Vapor Thermal Reveal

Category: Smartphone and Electronics Advertisements
Subcategory: Storage & Creator Peripherals
Concept ID: SE-013
Target Audience: Filmmakers, DITs, and creative professionals aged 22–45
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A ribbed anodized-aluminum portable SSD (`@PRODUCT_REFERENCE`) sits centered on a matte black steel bench (`@LOCATION_REFERENCE`) as delicate dry-ice mist curls slowly around its heat-sink fins to visualize sustained thermal transfer.

## Creative Objective

Communicate high-speed thermal dissipation and rugged creator build quality in 10 seconds.

## Why This Concept Works

Visualizing heat-sink cooling fins with slow-moving vapor makes an invisible technical spec—sustained write speed without throttling—immediately tangible.

## Visual Hook

Wisps of cool condensation vapor drift cleanly across deep CNC-machined cooling fins under razor-sharp rim light.

## Required References

- `@PRODUCT_REFERENCE`: Compact ribbed anodized-slate aluminum portable NVMe SSD (`@PRODUCT_REFERENCE`) with braided USB-C cable port and subtle chamfered edges.
- `@LOCATION_REFERENCE`: Matte black anodized steel workstation surface (`@LOCATION_REFERENCE`) inside a dark precision hardware studio with cool rim lighting.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Matte black anodized steel workstation surface (`@LOCATION_REFERENCE`) inside a dark precision hardware studio with cool rim lighting)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact ribbed anodized-slate aluminum portable NVMe SSD (`@PRODUCT_REFERENCE`) with braided USB-C cable port and subtle chamfered edges)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Extreme 85mm macro slider glide left-to-right across the CNC-milled cooling ribs of `@PRODUCT_REFERENCE` as thin vapor wisps curl cleanly past the metal fins.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, slow controlled pull-back revealing the full compact silhouette of `@PRODUCT_REFERENCE` centered on the dark steel bench as vapor settles.

## Main Production Prompt

### A. Video Objective
Communicate high-speed thermal dissipation and rugged creator build quality in 10 seconds.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Compact ribbed anodized-slate aluminum portable NVMe SSD (`@PRODUCT_REFERENCE`) with braided USB-C cable port and subtle chamfered edges.

### D. Environment, Physical Geography & Prop Continuity
Matte black anodized steel workstation surface (`@LOCATION_REFERENCE`) inside a dark precision hardware studio with cool rim lighting. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime lens on motorized slider, 24fps, crisp rack focus from front fin edge to full chassis.

### F. Lighting
Cool ice-blue rim strip overhead (6200K) + soft neutral top fill highlighting CNC aluminum ribs against deep matte black.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Extreme 85mm macro slider glide left-to-right across the CNC-milled cooling ribs of `@PRODUCT_REFERENCE` as thin vapor wisps curl cleanly past the metal fins.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, slow controlled pull-back revealing the full compact silhouette of `@PRODUCT_REFERENCE` centered on the dark steel bench as vapor settles.

### H. Audio
Crisp ambient studio tone with subtle airy mist hush. No dialogue, no music.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid warped cooling fins, melting metal edges, messy liquid puddles, garbled etched text, or flickering mist.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\, anchoring Scene 2 to \@PREVIOUS_SCENE_LAST_FRAME\.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate \@LOCATION_REFERENCE\ using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as \@PREVIOUS_SCENE_LAST_FRAME\, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** \[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping \@PREVIOUS_SCENE_LAST_FRAME\ between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

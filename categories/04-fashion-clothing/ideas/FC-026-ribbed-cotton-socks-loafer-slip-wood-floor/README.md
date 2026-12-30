# FC-026: The Penny Loafer & Ribbed Cream Sock Morning Slip-On

Category: Fashion and Clothing Advertisements
Subcategory: Footwear & Classic Ivy Style
Concept ID: FC-026
Target Audience: Ivy-style menswear & unisex loafer buyers aged 20–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing on a sunlit herringbone oak floor (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slips their ribbed-cream-socked foot cleanly into a gleaming burgundy cordovan penny loafer (`@PRODUCT_REFERENCE`) using a slender brass shoehorn.

## Creative Objective

Celebrate classic Ivy footwear ritual and rich cordovan leather luster.

## Why This Concept Works

Cordovan burgundy paired with cream ribbed socks and cuffed indigo denim is a viral menswear staple.

## Visual Hook

Fingertips slide a brass shoehorn cleanly behind a gleaming burgundy cordovan heel—stepping smoothly into classic penny loafers.

## Required References

- `@PERSON_REFERENCE`: Wearer (`@PERSON_REFERENCE`) wearing crisp cuffed raw selvedge jeans and heavyweight ribbed cream cotton crew socks.
- `@PRODUCT_REFERENCE`: Hand-sewn burgundy shell-cordovan beefroll penny loafers (`@PRODUCT_REFERENCE`) with gleaming natural leather heel stack.
- `@LOCATION_REFERENCE`: Sunlit herringbone oak apartment hallway floor (`@LOCATION_REFERENCE`) beside a woven doormat.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Wearer (`@PERSON_REFERENCE`) wearing crisp cuffed raw selvedge jeans and heavyweight ribbed cream cotton crew socks)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit herringbone oak apartment hallway floor (`@LOCATION_REFERENCE`) beside a woven doormat)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-sewn burgundy shell-cordovan beefroll penny loafers (`@PRODUCT_REFERENCE`) with gleaming natural leather heel stack)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm close-up as `@PERSON_REFERENCE` places the slender brass shoehorn inside the heel of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the cream-socked heel glides smoothly inside and settles firmly onto the herringbone oak floor.

## Main Production Prompt

### A. Video Objective
Celebrate classic Ivy footwear ritual and rich cordovan leather luster.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Wearer (`@PERSON_REFERENCE`) wearing crisp cuffed raw selvedge jeans and heavyweight ribbed cream cotton crew socks wearing/styling Hand-sewn burgundy shell-cordovan beefroll penny loafers (`@PRODUCT_REFERENCE`) with gleaming natural leather heel stack.

### D. Environment, Physical Geography & Prop Continuity
Sunlit herringbone oak apartment hallway floor (`@LOCATION_REFERENCE`) beside a woven doormat. Fixed spatial positions throughout.

### E. Cinematography
50mm low floor-level angle at ankle height, 24fps.

### F. Lighting
Warm crisp morning hallway sunbeams (4700K) catching glossy burgundy cordovan rolls.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm close-up as `@PERSON_REFERENCE` places the slender brass shoehorn inside the heel of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the cream-socked heel glides smoothly inside and settles firmly onto the herringbone oak floor.

### H. Audio
Soft leather heel slide, crisp brass shoehorn slip-out, and solid stacked-leather tap on oak wood. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny plastic patent shoes, extra feet, crooked denim cuffs, or distorted hands.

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

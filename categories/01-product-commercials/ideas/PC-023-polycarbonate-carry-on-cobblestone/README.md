# PC-023: Polycarbonate Carry-On Suitcase — Cobblestone 360° Spinner Glide

Category: 01. AI Product Commercials
Subcategory: Travel Luggage & Mobility
Concept ID: PC-023
Target Audience: D2C luggage brands, travel gear startups, and commercial directors
Recommended Platform: Instagram Reels / YouTube Shorts / Meta Ads
Duration: 15 seconds
Difficulty: Intermediate
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a rough European cobblestone street at golden hour (`0–8s`), a brushed-slate polycarbonate carry-on suitcase (`@PRODUCT_REFERENCE`) glides effortlessly over uneven stone without rattling or tipping. At `8.00s`, a hard cut lands inside a sleek airport terminal lounge as the telescoping handle clicks smoothly down beside a boarding pass.

## Creative Objective

Prove silent 360° spinner-wheel engineering and scratch-resistant polycarbonate durability in 15 seconds.

## Why This Concept Works

Every traveler hates loud, wobbly suitcase wheels on rough pavement—demonstrating effortless glide over cobblestones immediately sells build quality.

## Visual Hook

At `0.00–2.50s`, a low ground-level 50mm tracking shot follows dual spinner wheels rolling buttery-smooth over textured cobblestones in warm golden sunlight.

## Required References

- **Active References & Priority:**
  - `@PRODUCT_REFERENCE` — Ribbed brushed-slate polycarbonate carry-on suitcase with matte-black telescoping handle and dual spinner wheels. Controls shell ribbing, wheel housing, and logo badge only.
  - `@LOCATION_REFERENCE` — Golden-hour cobblestone street + sleek limestone airport lounge.
  - **Do Not Inherit:** Do not inherit flat white e-commerce cutouts from `@PRODUCT_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16 or 16:9, 24fps smooth gimbal motion
- 2 chained shots (`8s` cobblestone wheel glide + `7s` lounge handle click-down)
- Raw production foley only (whisper-quiet rubber wheel roll over stone -> crisp telescoping aluminum handle click)

## Production Assets Summary

- **Characters Required:** 0 human characters (product/environment-focused visual storytelling)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Golden-hour cobblestone street + sleek limestone airport lounge.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ribbed brushed-slate polycarbonate carry-on suitcase with matte-black telescoping handle and dual spinner wheels. Controls shell ribbing, wheel housing, and logo badge only.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0.00–8.00s, Scene 2: 8.00–15.00s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (`0.00–8.00s`)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (`8.00–15.00s`)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (`0.00–8.00s`):
Duration: 8 seconds.
Description: Low 50mm tracking shot (`10cm` above cobblestones) gliding beside `@PRODUCT_REFERENCE` as its dual rubberized spinner wheels roll smoothly over uneven stone without bouncing. `END STATE`: Smooth forward wheel glide. HARD CUT.

Scene 2 (`8.00–15.00s`):
Duration: 7 seconds.
Description: 50mm eye-level medium shot inside a sunlit airport terminal lounge; `@PRODUCT_REFERENCE` rolls to a crisp stop beside a travertine bench and a hand retracts the telescoping handle cleanly with a metallic click. `END STATE`: Sleek upright carry-on hero frame held through `15.00s`.

## Main Production Prompt

### A. Video Objective
Showcase silent spinner-wheel suspension and sleek polycarbonate design of a carry-on suitcase in 15 seconds.

### B. Visual Style
Photorealistic luxury travel commercial, ARRI Alexa 35 aesthetic. Palette: brushed slate polycarbonate (`#3E454C`), warm golden cobblestone (`#8C7A65`), matte black hardware (`#161719`), and sunlit limestone (`#DFD8CC`).

### C. Subject Description & Acting Task
One ribbed brushed-slate carry-on suitcase (`@PRODUCT_REFERENCE`) rolled cleanly by a traveler (cropped at the lower calf/trench-coat hem and hand on handle—zero face needed).

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** Shot 1: Textured cobblestones filling lower third, warm European street bokeh behind. Shot 2: Smooth limestone terminal floor with soft morning window light.
- **Prop Continuity:** Exact same `@PRODUCT_REFERENCE` ribbed shell, logo badge, and 4 dual spinner wheels across both shots.

### E. Cinematography
Shot 1: 50mm gimbal tracking shot `10cm` above ground level. Shot 2: 50mm medium shot at suitcase-handle height. Hard cut at `8.00s`.

### F. Lighting
Shot 1: Warm `3400K` low-angle golden-hour sun raking across the cobblestone texture and ribbed polycarbonate shell. Shot 2: Soft `5000K` architectural terminal daylight.

### G. Motion, Physics & Action Timing
- **Physics:** Dual rubberized spinner wheels rotate smoothly over uneven cobblestones with zero violent wobble or tipping; aluminum telescoping handle retracts straight down with crisp mechanical stop.
- **0.00–8.00s — THE COBBLESTONE GLIDE:** Low gimbal tracks beside `@PRODUCT_REFERENCE` rolling effortlessly across sunlit cobblestones. `END STATE`: Smooth steady roll. HARD CUT.
- **8.00–15.00s — THE LOUNGE ARRIVAL:** Suitcase rolls to a smooth stop on limestone floor; clean hand presses top button and slides telescoping handle smoothly down (`11.0s`), exiting frame cleanly for a steady hero hold through `15.00s`. `END STATE`: Sleek upright carry-on.

### H. Audio
Raw production foley only: remarkably quiet, damped rubber wheel hum over cobblestones (`0–8s`), smooth stop, and crisp metallic handle retraction click (`11.0s`). No music, no narrator, no subtitles.

### I. Ending
50mm hero view of `@PRODUCT_REFERENCE` standing upright on sunlit limestone with clean negative space above for brand tagline, held through `15.00s`.

### J. Negative Instructions & Continuity Lock
1. Rigid `@PRODUCT_REFERENCE` ribbed polycarbonate shell and 4 intact spinner wheels.
2. Natural 5-finger hand retracting handle in Shot 2.
3. Zero wobbling/bending handles and zero white cutout bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (2 chained I2V shots via `@PREVIOUS_SCENE_LAST_FRAME`)

[Shot 1 — 8s I2V] Anchor `@PRODUCT_REFERENCE` (ribbed brushed-slate polycarbonate carry-on suitcase) on a golden-hour cobblestone street (`@LOCATION_REFERENCE`); exclude white studio background. Low 50mm gimbal tracking shot 10cm above ground as its dual rubberized spinner wheels roll smoothly and steadily over uneven stone with zero wobble. Negative prompt: detached wheels, bending handle, wobbling shell, deformed legs, white studio background. [Shot 2 — 7s I2V] Inside a sunlit limestone airport lounge, the suitcase stops smoothly and a hand clicks the telescoping handle cleanly down before exiting.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & audio-visual workflows)

ACTIVE REFERENCES: `@PRODUCT_REFERENCE` (ribbed slate carry-on suitcase & spinner wheels); `@LOCATION_REFERENCE` (golden cobblestones & limestone terminal).
[0.00–8.00s — SHOT 1 COBBLESTONE GLIDE] Low 50mm gimbal track 10cm above stone following `@PRODUCT_REFERENCE` rolling effortlessly over sunlit cobblestones without wobble. HARD CUT.
[8.00–15.00s — SHOT 2 LOUNGE STOP] 50mm medium shot in sunlit limestone lounge; suitcase stops cleanly, a hand retracts the telescoping handle with a crisp metallic click at 11.0s and exits, holding steady through 15.00s.
AUDIO (RAW FOLEY ONLY): Quiet damped wheel roll over stone (0–8s) and crisp aluminum handle click (11.0s). No music, no narrator, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling 1.6 / 2.x I2V & Omni Reference workflows)

Anchor `@PRODUCT_REFERENCE` via Omni Reference. Shot 1 (0–8s): Low 50mm tracking shot following the slate carry-on rolling smoothly over golden-hour cobblestones with zero wobble. Shot 2 (8–15s): Inside a bright limestone terminal lounge, suitcase stops and a hand smoothly retracts the telescoping handle before exiting cleanly.

## How to Generate

1. **Pre-generation preparation:** Prepare 1080p keyframes for Shot 1 (Cobblestone wheel roll) and Shot 2 (Lounge arrival).
2. **Reference images:** Upload keyframe + `@PRODUCT_REFERENCE`.
3. **Initial image / last frame:** Keep shell ribbing and color consistent between outdoor golden hour and indoor daylight.
4. **Main action & subject movement:** Crop traveler at mid-calf/wrist so focus stays 100% on the suitcase.
5. **Camera & lighting control:** Keep ground-level tracking steady to emphasize smooth suspension.
6. **Continuity & iteration:** If wheels detach or blur, slow the rolling speed cue to *"unhurried walking pace"*.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Testing wheels on cobblestones (`Shot 1`) and showing the crisp handle click (`Shot 2`) covers both durability and elegance in 15 seconds.

## Recommended Settings

- **Happy Wan:** 2 chained I2V clips (8s + 7s).
- **Seedance:** Multi-shot 15s on 2.5+.
- **Kling:** 2 sequential I2V clips with Omni Reference.

## Common Mistakes

- **Prompting "fast sprint through crowded airport":** Causes wheel blur and distorted background people. Keep pace calm and architectural.

## Improvement Tips

- **Pass 2:** Add *"subtle warm golden specular glints running down the vertical polycarbonate ribs"* in Shot 1.

## Research References

- D2C travel luggage mobility commercials (Vimeo / Behance commercial reels), Research Date: 2026-12-31, Observed technique: Low-angle cobblestone wheel-suspension tracking into lounge arrival; transformed into an original 15s carry-on spot.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

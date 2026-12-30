# PC-016: Architectural Brass Table Lamp — Dusk-to-Glow Interior Reveal

Category: 01. AI Product Commercials
Subcategory: Home Decor & Architectural Lighting
Concept ID: PC-016
Target Audience: Lighting designers, luxury home decor D2C brands, and interior stylists
Recommended Platform: Instagram Reels / Pinterest / YouTube Shorts
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A sculptural spun-brass dome table lamp (`@PRODUCT_REFERENCE`) sits on a travertine console in a cool blue-hour living room. As an unseen finger touches the brushed-brass base (`2.00s`), warm `2400K` light blooms softly across the travertine stone and walnut paneling while a 50mm lens executes a slow, serene 15-degree arc.

## Creative Objective

Demonstrate how one sculptural lighting piece transforms an entire room's emotional warmth in 10 seconds.

## Why This Concept Works

Lighting commercials sell *atmosphere*, not watts. Watching cool twilight stone instantly bathe in warm `2400K` brass reflection delivers an immediate "I want my home to feel like this" response.

## Visual Hook

At `0.00–2.50s`, the cool blue-hour room sits in quiet twilight until `@PRODUCT_REFERENCE` ignites with a rich, warm `2400K` amber pool across travertine stone.

## Required References

- **Active References & Priority:**
  - `@PRODUCT_REFERENCE` — Sculptural spun-brass dome table lamp with cylindrical stem. Controls dome curve, brass finish, and base proportions only.
  - `@LOCATION_REFERENCE` — Travertine stone console table against warm walnut wall paneling at blue hour.
  - **Do Not Inherit:** Do not inherit flat white e-commerce cutouts from `@PRODUCT_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16 or 16:9, 24fps smooth motion
- Single 10-second continuous 50mm arc (`15°`)
- Raw production foley only (delicate metallic touch-dimmer click at `2.0s`, quiet evening room stillness)

## Production Assets Summary

- **Characters Required:** 0 human characters (product/environment-focused visual storytelling)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Travertine stone console table against warm walnut wall paneling at blue hour.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculptural spun-brass dome table lamp with cylindrical stem. Controls dome curve, brass finish, and base proportions only.)
- **Total Scenes Required:** 1 scene(s) (Scene 1: 0.00–10.00s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (`0.00–10.00s`)](prompts/scenes/scene-01.md)

## Scene Breakdown

Scene 1 (`0.00–10.00s`):
Duration: 10 seconds.
Description: 50mm eye-level shot (`0–2.2s` cool twilight lamp unlit; `2.2–4.0s` smooth warm `2400K` light bloom spreading across brass dome interior and travertine stone; `4.0–10.0s` slow 15-degree arc settling into a serene warm-lit hero composition). `END STATE`: Sculptural glowing lamp centered on travertine.

## Main Production Prompt

### A. Video Objective
Showcase the sculptural silhouette and warm atmospheric transformability of a spun-brass table lamp in 10 seconds.

### B. Visual Style
Photorealistic architectural digest interior commercial, ARRI Alexa 35 aesthetic, subtle organic grain. Palette transitions from cool blue-hour slate (`#3D4E60`) to warm `2400K` spun-brass amber (`#E0A24C`) and cream travertine (`#DDD5C7`).

### C. Subject Description & Acting Task
One sculptural spun-brass dome table lamp (`@PRODUCT_REFERENCE`) resting solidly on a travertine stone console, completely stationary.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** Lamp centered on travertine console in midground; one small ceramic vessel resting stationary on far-left console edge; warm walnut vertical wall paneling behind; cool blue-hour window light from camera-left.
- **Prop Continuity:** Exact same lamp silhouette and stationary ceramic vessel; zero extra decor popping in.

### E. Cinematography
50mm spherical lens at lamp-dome height, shallow depth of field (`f/2.8`), executing a slow, serene 15-degree horizontal arc from front-left to front-center. Zero shake, zero digital zoom.

### F. Lighting
`0.00–2.00s`: Cool `5800K` twilight window fill only, lamp unlit. `2.00–10.00s`: Lamp ignites smoothly with rich `2400K` downward warm glow reflecting off the inner brass dome onto the porous travertine stone and walnut wall, balancing beautifully against the cool twilight shadows.

### G. Motion, Physics & Action Timing
- **Physics:** Smooth continuous dimmer ramp-up (`2.0–3.5s`) rather than a harsh strobe flash; physically accurate downward cone of warm light casting realistic soft shadow beneath the travertine edge and subtle warm speculars on the brushed brass stem.
- **0.00–2.20s — THE TWILIGHT HOOK:** Unlit brushed-brass lamp sits quietly in cool `5800K` blue-hour light as camera begins a slow 15-degree arc. `END STATE`: Lamp still unlit, quiet tension.
- **2.20–4.50s — THE WARM BLOOM:** Lamp illuminates smoothly via internal dimmer ramp, bathing the travertine console and walnut wall in a rich `2400K` golden pool. `END STATE`: Full warm illumination reached.
- **4.50–10.00s — THE SERENE HERO:** Camera completes the slow arc to centered front alignment, holding steady on the glowing architectural centerpiece through `10.00s`. `END STATE`: Cozy, magazine-ready glowing lamp frame.

### H. Audio
Raw production foley only: delicate crisp metallic tap/click at `2.0s`, subtle warm electrical hum fade-in, and serene evening room stillness. No music, no narrator, no subtitles.

### I. Ending
Centered 50mm hero view of `@PRODUCT_REFERENCE` glowing warmly against walnut paneling and travertine at blue hour, held steady through `10.00s`.

### J. Negative Instructions & Continuity Lock
1. Rigid `@PRODUCT_REFERENCE` brass dome and stem geometry—zero melting metal.
2. Smooth dimmer ramp (zero harsh strobing or flickering light).
3. Zero disembodied hands and zero white studio cutout bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (Wan 2.1 / Wan 2.2 I2V / First-Last-Frame workflows)

Animate the starting 50mm interior keyframe of `@PRODUCT_REFERENCE` (sculptural spun-brass dome table lamp on a travertine console against walnut paneling at blue hour); exclude white studio background. `0–2.2s`: Cool `5800K` twilight fills the quiet room with the lamp unlit as camera begins a slow 15-degree arc. `2.2–4.5s`: The lamp smoothly illuminates with a warm `2400K` dimmer bloom, casting a golden pool across the porous travertine stone and walnut wall. `4.5–10s`: Camera settles calmly into centered front alignment, holding steady through 10s. Negative prompt: flickering strobe light, warped lamp dome, disembodied hands, changing decor, white studio background.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ & audio-visual workflows)

ACTIVE REFERENCES: `@PRODUCT_REFERENCE` (spun-brass dome lamp); `@LOCATION_REFERENCE` (travertine console & walnut paneling at blue hour `#3D4E60` / `#E0A24C`).
[0.00–10.00s — 50mm ARCHITECTURAL ARC] Slow serene 15-degree arc across `@PRODUCT_REFERENCE`. [0.00–2.20s] Cool `5800K` blue-hour stillness, lamp unlit. [2.20–4.50s] Smooth `2400K` warm dimmer bloom spreading golden light across the travertine console and walnut wall. [4.50–10.00s] Calm centered hero hold through 10.00s.
AUDIO (RAW FOLEY ONLY): Delicate metallic touch-dimmer tap at 2.0s and quiet evening stillness. No music, no narrator, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Start/End Frame + Omni Reference workflows)

Use Start/End Frame with Omni Reference for `@PRODUCT_REFERENCE`: Start Frame shows the unlit brass lamp in cool `5800K` blue hour; End Frame shows the same lamp glowing warmly (`2400K`) across travertine and walnut paneling. Animate a slow 50mm 15-degree arc (`0–10s`) with a smooth dimmer bloom at `2.2s`, holding steady on the warm centerpiece through `10s`.

## How to Generate

1. **Pre-generation preparation:** Generate two aligned 1080p keyframes of `@PRODUCT_REFERENCE` on travertine: `Unlit Blue Hour` (Start) and `Warm 2400K Lit` (End).
2. **Reference images:** Upload Start Frame, End Frame, and `@PRODUCT_REFERENCE`.
3. **Initial image / last frame:** Start/End Frame interpolation delivers the cleanest dimmer transition.
4. **Main action & subject movement:** Keep lamp and decor 100% stationary; confine motion to the smooth 15° arc and warm light bloom.
5. **Camera & lighting control:** Contrast `5800K` cool twilight against `2400K` warm brass glow.
6. **Continuity & iteration:** If light flickers on ignition, add *"smooth gradual dimmer fade-in over 2 seconds"*.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Pairing `5800K` blue hour with a `2400K` warm bloom creates natural complementary color contrast without artificial grading.

## Recommended Settings

- **Happy Wan:** First-Last-Frame / I2V 10s (or 2x 5s chained).
- **Seedance:** I2V 10s with touch-tap foley on 2.5+.
- **Kling:** Start/End Frame mode 10s with Omni Reference.

## Common Mistakes

- **Prompting "lamp turns on" in bright noon daylight:** Makes the warm glow nearly invisible. Always pair with blue hour or dusk.

## Improvement Tips

- **Pass 2:** Add *"soft warm light catching the porous texture of the cream travertine console"*.

## Research References

- Architectural lighting dusk-to-glow interior commercials (Behance / Vimeo design spots), Research Date: 2026-12-31, Observed technique: Blue-hour unlit opener ramping smoothly into `2400K` practical warmth; transformed into an original 10s brass lamp commercial.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

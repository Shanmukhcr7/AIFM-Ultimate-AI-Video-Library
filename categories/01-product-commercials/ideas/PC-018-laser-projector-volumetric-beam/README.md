# PC-018: Compact Laser Projector — Volumetric Light Beam & Dust Mote Cut

Category: 01. AI Product Commercials
Subcategory: Home Cinema & Smart Tech
Concept ID: PC-018
Target Audience: Home-cinema tech brands, D2C electronics startups, and commercial directors
Recommended Platform: YouTube Shorts / Instagram Reels / Launch Pages
Duration: 15 seconds
Difficulty: Intermediate
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In a darkened minimalist living room, a compact brushed-aluminum laser projector (`@PRODUCT_REFERENCE`) sits on a low oak credenza. As its lens clicks open (`2.00s`), a razor-sharp volumetric beam of light slices across the room through drifting dust motes, painting a crisp cinema horizon onto a bare plaster wall.

## Creative Objective

Turn a compact portable projector into a dramatic architectural cinema experience in 15 seconds.

## Why This Concept Works

Side-profiling a volumetric light beam cutting through a dark room makes optical brightness and contrast immediately visible without showing fake TV screen mockups.

## Visual Hook

At `0.00–3.00s`, a bright geometric cone of light ignites from the glass lens of `@PRODUCT_REFERENCE`, illuminating suspended dust motes in slow motion.

## Required References

- **Active References & Priority:**
  - `@PRODUCT_REFERENCE` — Minimalist brushed-aluminum portable laser projector with recessed glass lens. Controls chassis silhouette and lens placement only.
  - `@LOCATION_REFERENCE` — Darkened minimalist living room with oak credenza and bare warm-plaster wall.
  - **Do Not Inherit:** Do not inherit flat white e-commerce cutouts from `@PRODUCT_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 16:9 or 9:16, 24fps filmic motion
- 2 chained shots (`8s` lens ignition & beam glide + `7s` wide room cinema reveal)
- Raw production foley only (crisp quiet mechanical lens shutter, faint cooling fan whisper)

## Production Assets Summary

- **Characters Required:** 0 human characters (product/environment-focused visual storytelling)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Darkened minimalist living room with oak credenza and bare warm-plaster wall.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist brushed-aluminum portable laser projector with recessed glass lens. Controls chassis silhouette and lens placement only.)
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
Description: 85mm side-angle close-up on `@PRODUCT_REFERENCE`'s glass lens; lens illuminates (`2.0s`), shooting a crisp volumetric beam through floating dust motes while camera tracks gently along the beam. `END STATE`: Luminous beam cone filling right frame. HARD CUT.

Scene 2 (`8.00–15.00s`):
Duration: 7 seconds.
Description: 35mm wide room shot from behind/beside credenza showing the crisp beam slicing across the darkened room onto a bright, vivid projected cinema frame on the plaster wall. `END STATE`: Balanced home-cinema hero frame held steady through `15.00s`.

## Main Production Prompt

### A. Video Objective
Communicate laser-sharp brightness and portable home-cinema atmosphere for a compact projector in 15 seconds.

### B. Visual Style
Photorealistic architectural tech commercial, ARRI Alexa 35 aesthetic, rich chiaroscuro contrast. Palette: deep shadow charcoal (`#121417`), brushed aluminum (`#9EA5AD`), warm oak (`#6B4B30`), and luminous cyan-gold volumetric beam (`#9ED8E8` / `#F2C97D`).

### C. Subject Description & Acting Task
One compact brushed-aluminum laser projector (`@PRODUCT_REFERENCE`) resting solidly on an oak credenza, completely stationary.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** Shot 1: Projector on left, volumetric beam shooting right across dark room. Shot 2: Credenza in lower-left foreground, bare plaster wall across background catching the projected frame.
- **Prop Continuity:** Exact same `@PRODUCT_REFERENCE` chassis and lens position across both shots.

### E. Cinematography
Shot 1: 85mm macro side-profile tracking smoothly forward along the beam. Shot 2: 35mm wide rectilinear architectural shot. Hard cut at `8.00s`.

### F. Lighting
Room in deep blue-hour darkness (`0–2s`), then illuminated primarily by the crisp volumetric beam projecting from `@PRODUCT_REFERENCE`'s lens (`2–15s`), casting natural bounce light back onto the oak credenza and aluminum bezel.

### G. Motion, Physics & Action Timing
- **Physics:** Straight geometric light cone with crisp beam edges; fine dust motes drift slowly and catch vivid colors inside the beam; zero lens-flare clutter.
- **0.00–2.00s — THE IGNITION:** Quiet dark credenza; faint power indicator wakes on `@PRODUCT_REFERENCE`. `END STATE`: Lens ready.
- **2.00–8.00s — THE BEAM GLIDE:** Volumetric beam shoots cleanly from the glass lens as camera tracks gently alongside it, illuminating drifting dust motes. `END STATE`: Luminous beam filling frame-right. HARD CUT.
- **8.00–15.00s — THE WALL CINEMA:** 35mm wide shot showing the beam slicing across the dark living room onto a crisp, vibrant projected mountain-sunset image on the plaster wall, holding steady through `15.00s`. `END STATE`: Serene home-cinema hero frame.

### H. Audio
Raw production foley only: subtle crisp electronic startup chime at `2.0s`, whisper-quiet cooling airflow, and calm dark room stillness. No music, no narrator, no subtitles.

### I. Ending
35mm architectural view of `@PRODUCT_REFERENCE` on the oak credenza projecting a vivid cinema frame across the dark room, held steady through `15.00s`.

### J. Negative Instructions & Continuity Lock
1. Rigid `@PRODUCT_REFERENCE` aluminum chassis and straight geometric beam cone.
2. Zero floating UI holograms or messy lens flares.
3. Zero white studio cutout bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (2 chained I2V shots via `@PREVIOUS_SCENE_LAST_FRAME`)

[Shot 1 — 8s I2V] Anchor `@PRODUCT_REFERENCE` (compact brushed-aluminum laser projector) on an oak credenza in a darkened minimalist room (`@LOCATION_REFERENCE`); exclude studio white background. 85mm side-angle close-up: at 2s, the recessed glass lens ignites, projecting a crisp geometric volumetric beam of light rightward through slowly drifting dust motes as camera glides gently along the beam. Negative prompt: curved light beam, floating UI text, lens flare clutter, warped chassis. [Shot 2 — 7s I2V] 35mm wide room shot showing the clean beam projecting a vivid landscape onto the plaster wall.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & audio-visual workflows)

ACTIVE REFERENCES: `@PRODUCT_REFERENCE` (brushed-aluminum compact projector); `@LOCATION_REFERENCE` (darkened oak-and-plaster living room).
[0.00–8.00s — SHOT 1 BEAM IGNITION] 85mm side close-up: at 2.0s `@PRODUCT_REFERENCE` projects a sharp volumetric beam through drifting dust motes as camera tracks gently alongside it. END STATE: Luminous beam cone. HARD CUT.
[8.00–15.00s — SHOT 2 ROOM REVEAL] 35mm wide shot showing the beam slicing across the dark room onto a vibrant projected sunset landscape on the plaster wall, held steady through 15.00s.
AUDIO (RAW FOLEY ONLY): Crisp subtle startup chime at 2.0s and whisper-quiet room stillness. No music, no narrator, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling 1.6 / 2.x I2V & Omni Reference workflows)

Anchor `@PRODUCT_REFERENCE` via Omni Reference on an oak credenza in a dark room. Shot 1 (0–8s): 85mm side close-up as the glass lens ignites a crisp volumetric beam through drifting dust motes. Shot 2 (8–15s): 35mm wide shot showing the beam projecting a vibrant landscape onto the plaster wall. Keep beam edges geometrically straight.

## How to Generate

1. **Pre-generation preparation:** Prepare 1080p keyframes for Shot 1 (side lens) and Shot 2 (wide room).
2. **Reference images:** Upload keyframe + `@PRODUCT_REFERENCE`.
3. **Initial image / last frame:** Keep Shot 1 and Shot 2 beams aligned left-to-right.
4. **Main action & subject movement:** Confine motion to beam ignition, dust motes, and smooth tracking.
5. **Camera & lighting control:** Let the projected beam be the primary room light source.
6. **Continuity & iteration:** If beam looks milky, reduce dust density in the prompt.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Side-profiling the volumetric beam turns projector lumens into tangible cinematic atmosphere.

## Recommended Settings

- **Happy Wan:** 2 chained I2V clips (8s + 7s).
- **Seedance:** Multi-shot 15s on 2.5+.
- **Kling:** 2 sequential I2V clips with Omni Reference.

## Common Mistakes

- **Prompting a bright daytime room:** Washes out the volumetric beam completely.

## Improvement Tips

- **Pass 2:** Add *"subtle warm bounce light from the wall illuminating the oak credenza"* in Shot 2.

## Research References

- Consumer tech volumetric beam cinematography (Behance / Vimeo hardware reels), Research Date: 2026-12-31, Observed technique: Side-profiled volumetric projector cone illuminating dust motes; transformed into an original 15s laser projector spot.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# PC-007: Aquatic Fragrance Bottle — Dark-Field Caustic Ripple Reveal

Category: 01. AI Product Commercials
Subcategory: Fragrance & Luxury Glassware
Concept ID: PC-007
Target Audience: Luxury fragrance houses, beauty directors, and tabletop cinematographers
Recommended Platform: Instagram Reels / YouTube Shorts / Luxury Campaign Landing Page
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A heavy-base crystal perfume flacon (`@PRODUCT_REFERENCE`) stands in 1cm of still water on a submerged mirror tray. A single concentric water droplet triggers rhythmic caustic light waves that crawl up the dark-field edge-lit glass and across the pale mineral backdrop while a 100mm macro lens racks focus from foreground ripples to the crisp front label.

## Creative Objective

Evoke cool aquatic luxury and sculptural glass purity through real optical caustics rather than artificial CGI sparkles.

## Why This Concept Works

Dark-field edge lighting (vertical strip lights behind the bottle edges with black negative fill in front) gives clear glass a three-dimensional sculptural contour, while organic caustic ripples signal freshness and sensory depth.

## Visual Hook

At `0.00–2.50s`, a crystal-clear water droplet strikes the foreground mirror pool in 120fps slow motion, sending luminous caustic light rings dancing upward across the perfume flacon.

## Required References

- **Active References & Priority:**
  - `@PRODUCT_REFERENCE` — Heavy-base rectangular crystal perfume bottle with metallic cap and front label. Controls glass silhouette, cap geometry, and label typography only.
  - `@LOCATION_REFERENCE` — Shallow dark-mirror water tray in front of a soft ocean-slate gradient backdrop.
  - **Do Not Inherit:** Do not inherit flat white e-commerce cutouts from `@PRODUCT_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16 or 16:9, 24fps camera motion with 120fps fluid-ripple feel
- Pre-generated 1080p starting keyframe of `@PRODUCT_REFERENCE` standing in shallow water
- Raw production foley only (single resonant water drop, gentle ripple lap, quiet studio air)

## Production Assets Summary

- **Characters Required:** 0 human characters (product/environment-focused visual storytelling)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Shallow dark-mirror water tray in front of a soft ocean-slate gradient backdrop.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavy-base rectangular crystal perfume bottle with metallic cap and front label. Controls glass silhouette, cap geometry, and label typography only.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0.00–6.00s, Scene 2: 6.00–15.00s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (`0.00–6.00s`)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (`6.00–15.00s`)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (`0.00–6.00s`):
Duration: 6 seconds.
Description: 100mm macro low-angle shot focused on the foreground water surface as a single droplet impacts, sending concentric rings and crawling caustics across the bottle base. `END STATE`: Concentric rings reaching the glass base.

Scene 2 (`6.00–15.00s`):
Duration: 9 seconds.
Description: Smooth macro rack focus from water ripples onto the front label paired with a slow 12-degree micro-dolly push-in; dark-field edge highlights glow along the beveled crystal edges while caustics shimmer softly behind. `END STATE`: Razor-sharp centered hero flacon held steady from `12.50s` to `15.00s`.

## Main Production Prompt

### A. Video Objective
Communicate crisp aquatic prestige and sculptural glass craftsmanship for a luxury perfume commercial.

### B. Visual Style
Photorealistic luxury fragrance cinematography, ARRI Alexa 35 aesthetic, subtle organic film grain, zero CGI glitter. Palette: glacial aqua (`#89B8C4`), deep ocean slate (`#13222B`), crystal clear (`#EBF4F6`), and brushed silver cap (`#C5CCD1`).

### C. Subject Description & Acting Task
One heavy-base crystal perfume bottle (`@PRODUCT_REFERENCE`) standing upright and 100% rigid in 1cm of clear water, with fine glycerin-style condensation beads clinging motionless to the upper glass shoulders.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** Perfume flacon centered in midground; shallow reflective water pool filling the lower foreground; soft ocean-slate seamless backdrop behind catching projected water caustics.
- **Prop Continuity:** Exactly one perfume flacon with attached metallic cap; zero floating caps, zero extra bottles.

### E. Cinematography
100mm true macro spherical lens at water-surface elevation (`3cm` above tray), controlled rack focus from foreground water ripple (`0–6s`) to crisp front label (`6–10s`), paired with a slow 10% micro-dolly push-in. Zero shake, zero digital zoom.

### F. Lighting
Dark-field edge lighting: two narrow vertical softbox strips positioned behind the bottle left and right to create glowing luminous outlines along the crystal bevels, while black negative-fill cards in front sculpt sleek dark gradients down the glass face. A hard 45-degree Fresnel spot bounces off the submerged water to project crawling organic caustics onto the slate backdrop.

### G. Motion, Physics & Action Timing
- **Physics:** Real concentric circular water waves propagating smoothly across shallow water; authentic optical caustic light bands refracting through the perfume liquid inside the bottle; condensation beads remain stationary on the glass shoulders.
- **0.00–6.00s — THE CAUSTIC DROP:** Focus locked on foreground water as a single clear droplet hits (`1.2s`), sending smooth concentric ripples outward toward the bottle base while luminous caustics awaken across the backdrop. `END STATE`: Ripples touching the glass base.
- **6.00–12.00s — THE RACK & PUSH:** Rack focus glides smoothly onto `@PRODUCT_REFERENCE`'s front label as the 100mm macro camera executes a gentle 10% push-in; internal perfume liquid shimmers with refracted caustics. `END STATE`: Crisp hero bottle centered.
- **12.00–15.00s — THE HERO HOLD:** Camera settles rock-steady on the glowing edge-lit flacon while subtle background caustics continue drifting softly through `15.00s`. `END STATE`: Clean hero packshot.

### H. Audio
Raw production foley only: single resonant slow-motion water droplet chime at `1.2s`, delicate gentle water lap, and quiet luxury studio stillness. No music, no narrator, no subtitles.

### I. Ending
Centered 100mm macro hero frame of `@PRODUCT_REFERENCE` with razor-sharp label typography, glowing crystal edges, and gentle caustic light behind, held steady through `15.00s`.

### J. Negative Instructions & Continuity Lock
1. Rigid `@PRODUCT_REFERENCE` crystal bottle and legible front label typography—zero melting glass or gibberish text.
2. Attached metallic cap stays locked in place.
3. Zero chaotic splashing water, zero artificial CGI lens flares, and zero white cutout borders.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (Wan 2.1 / Wan 2.2 I2V workflows)

Animate the starting macro keyframe of `@PRODUCT_REFERENCE` (heavy crystal perfume bottle standing in 1cm shallow water before an ocean-slate backdrop). Use dark-field edge lighting with glowing vertical crystal edges and black negative-fill reflections on the glass front. `0–6s`: Focus on foreground water as one clear droplet impacts, sending smooth concentric ripples outward while organic caustic light patterns crawl across the slate backdrop. `6–12s`: Rack focus smoothly onto the front label with a gentle 10% 100mm macro push-in. `12–15s`: Hold steady on the crisp centered hero bottle. Negative prompt: warped label text, melting glass, detached cap, chaotic splash, CGI sparkles, flickering edges.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ & audio-visual workflows)

ACTIVE REFERENCES: `@PRODUCT_REFERENCE` (crystal perfume flacon, cap, label); `@LOCATION_REFERENCE` (shallow water mirror tray, `#89B8C4` / `#13222B` ocean-slate palette).
[0.00–15.00s — CONTINUOUS 100mm MACRO] Dark-field edge lighting with glowing crystal contours and crawling water caustics. [0.00–6.00s] Focus on foreground water as a single droplet creates concentric ripples and luminous caustics across the backdrop. [6.00–12.00s] Smooth rack focus onto `@PRODUCT_REFERENCE` front label with a 10% micro-dolly push-in. [12.00–15.00s] Steady hero hold through 15.00s.
AUDIO (RAW FOLEY ONLY): Resonant water droplet impact at 1.2s, delicate water lap, quiet stillness. No music, no narrator, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling 1.6 / 2.x I2V & Omni Reference workflows)

Anchor `@PRODUCT_REFERENCE` via Omni Reference standing in 1cm shallow water with dark-field edge lighting. Execute a slow 100mm macro 10% push-in with a rack focus from foreground concentric water ripples (`0–6s`) onto the crisp front label (`6–12s`), holding steady through `15s` as organic caustic light shimmers across the ocean-slate backdrop and through the glass.

## How to Generate

1. **Pre-generation preparation:** Composite `@PRODUCT_REFERENCE` onto a shallow dark-mirror water tray keyframe (`@LOCATION_REFERENCE`).
2. **Reference images:** Upload keyframe + `@PRODUCT_REFERENCE`.
3. **Initial image / last frame:** Starting keyframe protects bottle proportions and label text.
4. **Main action & subject movement:** Keep bottle stationary; confine motion to the droplet ripple, caustic light waves, and 10% push-in.
5. **Camera & lighting control:** Specify dark-field edge lighting + negative fill so glass keeps crisp dark contrast.
6. **Continuity & iteration:** If caustics look too busy, specify *"slow gentle caustic waves on background wall only"*.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Dark-field edge lighting + black card negative fill solves the #1 AI glass problem (muddy grey reflections).

## Recommended Settings

- **Happy Wan:** I2V 720p/1080p, 15s (chained via 5s/10s blocks with `@PREVIOUS_SCENE_LAST_FRAME`).
- **Seedance:** I2V 15s with raw foley on 2.5+.
- **Kling:** I2V 10s + 5s extension with Omni Reference.

## Common Mistakes

- **Front-lighting clear glass:** Makes the bottle look flat and cheap. Always use edge strips + negative fill.

## Improvement Tips

- **Pass 2:** Add *"stationary fine condensation beads on upper glass shoulders"* for tactile freshness.

## Research References

- Luxury perfume submerged-mirror caustics & dark-field edge lighting (YaroFlasher / Profoto commercial guides), Research Date: 2026-12-31, Observed technique: Concentric droplet ripples over submerged mirror + dark-field vertical edge strips + rack focus; transformed into an original 15s fragrance spot.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

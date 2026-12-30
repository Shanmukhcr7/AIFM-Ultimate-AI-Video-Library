# Scene 2 Prompt (`6.00–15.00s`) — PC-076: Machined Aluminum Record Stabilizer — Vinyl Spin & Needle Drop

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 1 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Walnut-plinth audiophile turntable with spinning black 180g vinyl LP in warm evening room.; camera framing comes from this prompt).
- `@PRODUCT_REFERENCE`: Hero product geometry, finish, and label lock (Heavy knurled brushed-aluminum cylindrical vinyl record stabilizer weight. Controls knurled grip, chamfered top, and silver finish only.).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** Shot 1: Center spindle and spinning black LP on walnut turntable. Shot 2: Tonearm stylus on right foreground, spinning `@PRODUCT_REFERENCE` stabilizer centered-left in soft midground bokeh.
- **Prop Continuity:** Exact same `@PRODUCT_REFERENCE` knurled aluminum weight and spinning black LP across both shots.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic luxury audiophile commercial, ARRI Alexa 35 aesthetic. Palette: brushed silver aluminum (`#C4C9CE`), glossy black vinyl (`#141517`), warm walnut plinth (`#593A22`), and `2900K` lamp amber (`#E09C48`). Camera/Optics: Shot 1: 65mm eye-level turntable shot. Shot 2: 100mm macro at vinyl-surface elevation with gentle 8% push-in. Hard cut at `6.00s`. Lighting: Warm `2900K` evening floor-lamp light from back-left creating a crisp radial specular reflection sweeping across the spinning vinyl grooves and catching the knurled aluminum ridges.

**SUBJECT & MOTION TASK:**
- **PRIMARY ACTION:** Execute Scene 2 (Duration: 9 seconds. Description: 100mm macro shot angled across the spinning vinyl grooves toward `@PRODUCT_REFERENCE` in the midground; tonearm stylus lowers gently onto the outer vinyl track (`8.5s`) as warm `2900K` light gleams across spinning grooves and knurled aluminum. `END STATE`: Needle tracking cleanly, stabilizer spinning smoothly.) with realistic physical weight, inertia, and micro-detail.

**ACTION TIMING & SHOT LIST:**
- **6.00–15.00s — SCENE 2 BEAT:** Duration: 9 seconds. Description: 100mm macro shot angled across the spinning vinyl grooves toward `@PRODUCT_REFERENCE` in the midground; tonearm stylus lowers gently onto the outer vinyl track (`8.5s`) as warm `2900K` light gleams across spinning grooves and knurled aluminum. `END STATE`: Needle tracking cleanly, stabilizer spinning smoothly.
- **MOTION PROGRESSION:** - **Physics:** Heavy machined aluminum weight seats solidly on center spindle and rotates at steady `33⅓ RPM` with zero wobble; tonearm lowers slowly with damped hydraulic cueing onto the outer groove (`8.5s`).
- **0.00–6.00s — THE SPINDLE SEAT:** Clean hand lowers `@PRODUCT_REFERENCE` steadily onto the center spindle (`3.0s`) and exits cleanly as the knurled weight spins dead-true. `END STATE`: Stabilizer spinning smoothly. HARD CUT.
- **6.00–15.00s — THE NEEDLE DROP:** 100mm macro across spinning grooves with `@PRODUCT_REFERENCE` rotating smoothly behind; tonearm stylus lowers gently onto the vinyl edge (`8.5s`) and tracks smoothly through `15.00s`. `END STATE`: Needle in groove + spinning stabilizer.
- **END STATE:** Clean, stable composition at `15.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Rigid `@PRODUCT_REFERENCE` knurled aluminum cylinder spinning dead-true (zero eccentric wobble).
2. Natural 5-finger hand anatomy in Shot 1 (`0–4.5s`).
3. Zero gibberish text on record center label (covered cleanly by the aluminum weight) and zero white cutout bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Raw hi-fi foley only: soft solid aluminum-on-spindle seat (`3.0s`), delicate cue-lever click (`7.0s`), gentle authentic analog vinyl lead-in crackle (`8.5–15.0s`). No background music track, no narrator, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (2 chained I2V shots via `@PREVIOUS_SCENE_LAST_FRAME`)

[Shot 1 — 6s I2V] Anchor `@PRODUCT_REFERENCE` (knurled brushed-aluminum cylindrical vinyl record stabilizer weight) held over the center spindle of a spinning black vinyl LP on a walnut turntable in warm `2900K` evening light; exclude white studio background. Clean hand lowers the weight smoothly onto the center spindle (3s) and exits cleanly as it spins dead-true with zero wobble. Negative prompt: wobbling stabilizer, deformed fingers, warped vinyl record, white studio background. [Shot 2 — 9s I2V] 100mm macro across the spinning glossy black vinyl grooves: the tonearm stylus lowers gently onto the outer groove (2.5s) with the knurled aluminum weight spinning steadily in warm bokeh behind.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ & audio-visual workflows)

ACTIVE REFERENCES: `@PRODUCT_REFERENCE` (knurled brushed-aluminum record stabilizer); `@LOCATION_REFERENCE` (walnut turntable & black vinyl LP `#141517` / `#E09C48`).
[0.00–6.00s — SHOT 1 SPINDLE SEAT] 65mm shot: clean hand lowers `@PRODUCT_REFERENCE` smoothly onto the spinning vinyl center spindle (3.0s) and exits cleanly. END STATE: Dead-true spin. HARD CUT.
[6.00–15.00s — SHOT 2 NEEDLE DROP] 100mm macro 8% push-in across spinning grooves: tonearm lowers gently onto vinyl (8.5s) with `@PRODUCT_REFERENCE` spinning steadily behind through 15.00s.
AUDIO (RAW FOLEY ONLY): Aluminum spindle seat (3.0s), cue click (7.0s), warm analog vinyl lead-in crackle (8.5–15s). No music, no narrator, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling 1.6 / 2.x I2V & Omni Reference workflows)

Anchor `@PRODUCT_REFERENCE` via Omni Reference over a walnut turntable in warm `2900K` light. Shot 1 (0–6s): 65mm shot lowering the knurled aluminum stabilizer cleanly onto the spinning vinyl center spindle and exiting. Shot 2 (6–15s): 100mm macro across spinning vinyl grooves as the tonearm stylus lowers gently onto the outer track with the stabilizer spinning behind.

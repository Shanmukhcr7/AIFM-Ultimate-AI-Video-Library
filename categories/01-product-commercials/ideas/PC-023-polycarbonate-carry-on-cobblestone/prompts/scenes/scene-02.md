# Scene 2 Prompt (`8.00–15.00s`) — PC-023: Polycarbonate Carry-On Suitcase — Cobblestone 360° Spinner Glide

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 1 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Golden-hour cobblestone street + sleek limestone airport lounge.; camera framing comes from this prompt).
- `@PRODUCT_REFERENCE`: Hero product geometry, finish, and label lock (Ribbed brushed-slate polycarbonate carry-on suitcase with matte-black telescoping handle and dual spinner wheels. Controls shell ribbing, wheel housing, and logo badge only.).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** Shot 1: Textured cobblestones filling lower third, warm European street bokeh behind. Shot 2: Smooth limestone terminal floor with soft morning window light.
- **Prop Continuity:** Exact same `@PRODUCT_REFERENCE` ribbed shell, logo badge, and 4 dual spinner wheels across both shots.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic luxury travel commercial, ARRI Alexa 35 aesthetic. Palette: brushed slate polycarbonate (`#3E454C`), warm golden cobblestone (`#8C7A65`), matte black hardware (`#161719`), and sunlit limestone (`#DFD8CC`). Camera/Optics: Shot 1: 50mm gimbal tracking shot `10cm` above ground level. Shot 2: 50mm medium shot at suitcase-handle height. Hard cut at `8.00s`. Lighting: Shot 1: Warm `3400K` low-angle golden-hour sun raking across the cobblestone texture and ribbed polycarbonate shell. Shot 2: Soft `5000K` architectural terminal daylight.

**SUBJECT & MOTION TASK:**
- **PRIMARY ACTION:** Execute Scene 2 (Duration: 7 seconds. Description: 50mm eye-level medium shot inside a sunlit airport terminal lounge; `@PRODUCT_REFERENCE` rolls to a crisp stop beside a travertine bench and a hand retracts the telescoping handle cleanly with a metallic click. `END STATE`: Sleek upright carry-on hero frame held through `15.00s`.) with realistic physical weight, inertia, and micro-detail.

**ACTION TIMING & SHOT LIST:**
- **8.00–15.00s — SCENE 2 BEAT:** Duration: 7 seconds. Description: 50mm eye-level medium shot inside a sunlit airport terminal lounge; `@PRODUCT_REFERENCE` rolls to a crisp stop beside a travertine bench and a hand retracts the telescoping handle cleanly with a metallic click. `END STATE`: Sleek upright carry-on hero frame held through `15.00s`.
- **MOTION PROGRESSION:** - **Physics:** Dual rubberized spinner wheels rotate smoothly over uneven cobblestones with zero violent wobble or tipping; aluminum telescoping handle retracts straight down with crisp mechanical stop.
- **0.00–8.00s — THE COBBLESTONE GLIDE:** Low gimbal tracks beside `@PRODUCT_REFERENCE` rolling effortlessly across sunlit cobblestones. `END STATE`: Smooth steady roll. HARD CUT.
- **8.00–15.00s — THE LOUNGE ARRIVAL:** Suitcase rolls to a smooth stop on limestone floor; clean hand presses top button and slides telescoping handle smoothly down (`11.0s`), exiting frame cleanly for a steady hero hold through `15.00s`. `END STATE`: Sleek upright carry-on.
- **END STATE:** Clean, stable composition at `15.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Rigid `@PRODUCT_REFERENCE` ribbed polycarbonate shell and 4 intact spinner wheels.
2. Natural 5-finger hand retracting handle in Shot 2.
3. Zero wobbling/bending handles and zero white cutout bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Raw production foley only: remarkably quiet, damped rubber wheel hum over cobblestones (`0–8s`), smooth stop, and crisp metallic handle retraction click (`11.0s`). No music, no narrator, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (2 chained I2V shots via `@PREVIOUS_SCENE_LAST_FRAME`)

[Shot 1 — 8s I2V] Anchor `@PRODUCT_REFERENCE` (ribbed brushed-slate polycarbonate carry-on suitcase) on a golden-hour cobblestone street (`@LOCATION_REFERENCE`); exclude white studio background. Low 50mm gimbal tracking shot 10cm above ground as its dual rubberized spinner wheels roll smoothly and steadily over uneven stone with zero wobble. Negative prompt: detached wheels, bending handle, wobbling shell, deformed legs, white studio background. [Shot 2 — 7s I2V] Inside a sunlit limestone airport lounge, the suitcase stops smoothly and a hand clicks the telescoping handle cleanly down before exiting.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & audio-visual workflows)

ACTIVE REFERENCES: `@PRODUCT_REFERENCE` (ribbed slate carry-on suitcase & spinner wheels); `@LOCATION_REFERENCE` (golden cobblestones & limestone terminal).
[0.00–8.00s — SHOT 1 COBBLESTONE GLIDE] Low 50mm gimbal track 10cm above stone following `@PRODUCT_REFERENCE` rolling effortlessly over sunlit cobblestones without wobble. HARD CUT.
[8.00–15.00s — SHOT 2 LOUNGE STOP] 50mm medium shot in sunlit limestone lounge; suitcase stops cleanly, a hand retracts the telescoping handle with a crisp metallic click at 11.0s and exits, holding steady through 15.00s.
AUDIO (RAW FOLEY ONLY): Quiet damped wheel roll over stone (0–8s) and crisp aluminum handle click (11.0s). No music, no narrator, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling 1.6 / 2.x I2V & Omni Reference workflows)

Anchor `@PRODUCT_REFERENCE` via Omni Reference. Shot 1 (0–8s): Low 50mm tracking shot following the slate carry-on rolling smoothly over golden-hour cobblestones with zero wobble. Shot 2 (8–15s): Inside a bright limestone terminal lounge, suitcase stops and a hand smoothly retracts the telescoping handle before exiting cleanly.

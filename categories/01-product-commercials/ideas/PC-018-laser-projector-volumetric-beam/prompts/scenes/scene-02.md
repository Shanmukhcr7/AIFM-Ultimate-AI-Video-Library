# Scene 2 Prompt (`8.00–15.00s`) — PC-018: Compact Laser Projector — Volumetric Light Beam & Dust Mote Cut

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 1 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Darkened minimalist living room with oak credenza and bare warm-plaster wall.; camera framing comes from this prompt).
- `@PRODUCT_REFERENCE`: Hero product geometry, finish, and label lock (Minimalist brushed-aluminum portable laser projector with recessed glass lens. Controls chassis silhouette and lens placement only.).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** Shot 1: Projector on left, volumetric beam shooting right across dark room. Shot 2: Credenza in lower-left foreground, bare plaster wall across background catching the projected frame.
- **Prop Continuity:** Exact same `@PRODUCT_REFERENCE` chassis and lens position across both shots.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic architectural tech commercial, ARRI Alexa 35 aesthetic, rich chiaroscuro contrast. Palette: deep shadow charcoal (`#121417`), brushed aluminum (`#9EA5AD`), warm oak (`#6B4B30`), and luminous cyan-gold volumetric beam (`#9ED8E8` / `#F2C97D`). Camera/Optics: Shot 1: 85mm macro side-profile tracking smoothly forward along the beam. Shot 2: 35mm wide rectilinear architectural shot. Hard cut at `8.00s`. Lighting: Room in deep blue-hour darkness (`0–2s`), then illuminated primarily by the crisp volumetric beam projecting from `@PRODUCT_REFERENCE`'s lens (`2–15s`), casting natural bounce light back onto the oak credenza and aluminum bezel.

**SUBJECT & MOTION TASK:**
- **PRIMARY ACTION:** Execute Scene 2 (Duration: 7 seconds. Description: 35mm wide room shot from behind/beside credenza showing the crisp beam slicing across the darkened room onto a bright, vivid projected cinema frame on the plaster wall. `END STATE`: Balanced home-cinema hero frame held steady through `15.00s`.) with realistic physical weight, inertia, and micro-detail.

**ACTION TIMING & SHOT LIST:**
- **8.00–15.00s — SCENE 2 BEAT:** Duration: 7 seconds. Description: 35mm wide room shot from behind/beside credenza showing the crisp beam slicing across the darkened room onto a bright, vivid projected cinema frame on the plaster wall. `END STATE`: Balanced home-cinema hero frame held steady through `15.00s`.
- **MOTION PROGRESSION:** - **Physics:** Straight geometric light cone with crisp beam edges; fine dust motes drift slowly and catch vivid colors inside the beam; zero lens-flare clutter.
- **0.00–2.00s — THE IGNITION:** Quiet dark credenza; faint power indicator wakes on `@PRODUCT_REFERENCE`. `END STATE`: Lens ready.
- **2.00–8.00s — THE BEAM GLIDE:** Volumetric beam shoots cleanly from the glass lens as camera tracks gently alongside it, illuminating drifting dust motes. `END STATE`: Luminous beam filling frame-right. HARD CUT.
- **8.00–15.00s — THE WALL CINEMA:** 35mm wide shot showing the beam slicing across the dark living room onto a crisp, vibrant projected mountain-sunset image on the plaster wall, holding steady through `15.00s`. `END STATE`: Serene home-cinema hero frame.
- **END STATE:** Clean, stable composition at `15.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Rigid `@PRODUCT_REFERENCE` aluminum chassis and straight geometric beam cone.
2. Zero floating UI holograms or messy lens flares.
3. Zero white studio cutout bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Raw production foley only: subtle crisp electronic startup chime at `2.0s`, whisper-quiet cooling airflow, and calm dark room stillness. No music, no narrator, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (2 chained I2V shots via `@PREVIOUS_SCENE_LAST_FRAME`)

[Shot 1 — 8s I2V] Anchor `@PRODUCT_REFERENCE` (compact brushed-aluminum laser projector) on an oak credenza in a darkened minimalist room (`@LOCATION_REFERENCE`); exclude studio white background. 85mm side-angle close-up: at 2s, the recessed glass lens ignites, projecting a crisp geometric volumetric beam of light rightward through slowly drifting dust motes as camera glides gently along the beam. Negative prompt: curved light beam, floating UI text, lens flare clutter, warped chassis. [Shot 2 — 7s I2V] 35mm wide room shot showing the clean beam projecting a vivid landscape onto the plaster wall.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & audio-visual workflows)

ACTIVE REFERENCES: `@PRODUCT_REFERENCE` (brushed-aluminum compact projector); `@LOCATION_REFERENCE` (darkened oak-and-plaster living room).
[0.00–8.00s — SHOT 1 BEAM IGNITION] 85mm side close-up: at 2.0s `@PRODUCT_REFERENCE` projects a sharp volumetric beam through drifting dust motes as camera tracks gently alongside it. END STATE: Luminous beam cone. HARD CUT.
[8.00–15.00s — SHOT 2 ROOM REVEAL] 35mm wide shot showing the beam slicing across the dark room onto a vibrant projected sunset landscape on the plaster wall, held steady through 15.00s.
AUDIO (RAW FOLEY ONLY): Crisp subtle startup chime at 2.0s and whisper-quiet room stillness. No music, no narrator, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling 1.6 / 2.x I2V & Omni Reference workflows)

Anchor `@PRODUCT_REFERENCE` via Omni Reference on an oak credenza in a dark room. Shot 1 (0–8s): 85mm side close-up as the glass lens ignites a crisp volumetric beam through drifting dust motes. Shot 2 (8–15s): 35mm wide shot showing the beam projecting a vibrant landscape onto the plaster wall. Keep beam edges geometrically straight.

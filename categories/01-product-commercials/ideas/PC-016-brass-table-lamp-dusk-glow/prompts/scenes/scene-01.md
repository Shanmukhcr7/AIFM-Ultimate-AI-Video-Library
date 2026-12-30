# Scene 1 Prompt (`0.00–10.00s`) — PC-016: Architectural Brass Table Lamp — Dusk-to-Glow Interior Reveal

**ACTIVE REFERENCES & PRIORITY:**
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Travertine stone console table against warm walnut wall paneling at blue hour.; camera framing comes from this prompt).
- `@PRODUCT_REFERENCE`: Hero product geometry, finish, and label lock (Sculptural spun-brass dome table lamp with cylindrical stem. Controls dome curve, brass finish, and base proportions only.).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** Lamp centered on travertine console in midground; one small ceramic vessel resting stationary on far-left console edge; warm walnut vertical wall paneling behind; cool blue-hour window light from camera-left.
- **Prop Continuity:** Exact same lamp silhouette and stationary ceramic vessel; zero extra decor popping in.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic architectural digest interior commercial, ARRI Alexa 35 aesthetic, subtle organic grain. Palette transitions from cool blue-hour slate (`#3D4E60`) to warm `2400K` spun-brass amber (`#E0A24C`) and cream travertine (`#DDD5C7`). Camera/Optics: 50mm spherical lens at lamp-dome height, shallow depth of field (`f/2.8`), executing a slow, serene 15-degree horizontal arc from front-left to front-center. Zero shake, zero digital zoom. Lighting: `0.00–2.00s`: Cool `5800K` twilight window fill only, lamp unlit. `2.00–10.00s`: Lamp ignites smoothly with rich `2400K` downward warm glow reflecting off the inner brass dome onto the porous travertine stone and walnut wall, balancing beautifully against the cool twilight shadows.

**SUBJECT & MOTION TASK:**
- **PRIMARY ACTION:** Execute Scene 1 (Duration: 10 seconds. Description: 50mm eye-level shot (`0–2.2s` cool twilight lamp unlit; `2.2–4.0s` smooth warm `2400K` light bloom spreading across brass dome interior and travertine stone; `4.0–10.0s` slow 15-degree arc settling into a serene warm-lit hero composition). `END STATE`: Sculptural glowing lamp centered on travertine.) with realistic physical weight, inertia, and micro-detail.

**ACTION TIMING & SHOT LIST:**
- **0.00–10.00s — SCENE 1 BEAT:** Duration: 10 seconds. Description: 50mm eye-level shot (`0–2.2s` cool twilight lamp unlit; `2.2–4.0s` smooth warm `2400K` light bloom spreading across brass dome interior and travertine stone; `4.0–10.0s` slow 15-degree arc settling into a serene warm-lit hero composition). `END STATE`: Sculptural glowing lamp centered on travertine.
- **MOTION PROGRESSION:** - **Physics:** Smooth continuous dimmer ramp-up (`2.0–3.5s`) rather than a harsh strobe flash; physically accurate downward cone of warm light casting realistic soft shadow beneath the travertine edge and subtle warm speculars on the brushed brass stem.
- **0.00–2.20s — THE TWILIGHT HOOK:** Unlit brushed-brass lamp sits quietly in cool `5800K` blue-hour light as camera begins a slow 15-degree arc. `END STATE`: Lamp still unlit, quiet tension.
- **2.20–4.50s — THE WARM BLOOM:** Lamp illuminates smoothly via internal dimmer ramp, bathing the travertine console and walnut wall in a rich `2400K` golden pool. `END STATE`: Full warm illumination reached.
- **4.50–10.00s — THE SERENE HERO:** Camera completes the slow arc to centered front alignment, holding steady on the glowing architectural centerpiece through `10.00s`. `END STATE`: Cozy, magazine-ready glowing lamp frame.
- **END STATE:** Clean, stable composition at `10.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Rigid `@PRODUCT_REFERENCE` brass dome and stem geometry—zero melting metal.
2. Smooth dimmer ramp (zero harsh strobing or flickering light).
3. Zero disembodied hands and zero white studio cutout bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Raw production foley only: delicate crisp metallic tap/click at `2.0s`, subtle warm electrical hum fade-in, and serene evening room stillness. No music, no narrator, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (Wan 2.1 / Wan 2.2 I2V / First-Last-Frame workflows)

Animate the starting 50mm interior keyframe of `@PRODUCT_REFERENCE` (sculptural spun-brass dome table lamp on a travertine console against walnut paneling at blue hour); exclude white studio background. `0–2.2s`: Cool `5800K` twilight fills the quiet room with the lamp unlit as camera begins a slow 15-degree arc. `2.2–4.5s`: The lamp smoothly illuminates with a warm `2400K` dimmer bloom, casting a golden pool across the porous travertine stone and walnut wall. `4.5–10s`: Camera settles calmly into centered front alignment, holding steady through 10s. Negative prompt: flickering strobe light, warped lamp dome, disembodied hands, changing decor, white studio background.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ & audio-visual workflows)

ACTIVE REFERENCES: `@PRODUCT_REFERENCE` (spun-brass dome lamp); `@LOCATION_REFERENCE` (travertine console & walnut paneling at blue hour `#3D4E60` / `#E0A24C`).
[0.00–10.00s — 50mm ARCHITECTURAL ARC] Slow serene 15-degree arc across `@PRODUCT_REFERENCE`. [0.00–2.20s] Cool `5800K` blue-hour stillness, lamp unlit. [2.20–4.50s] Smooth `2400K` warm dimmer bloom spreading golden light across the travertine console and walnut wall. [4.50–10.00s] Calm centered hero hold through 10.00s.
AUDIO (RAW FOLEY ONLY): Delicate metallic touch-dimmer tap at 2.0s and quiet evening stillness. No music, no narrator, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling Start/End Frame + Omni Reference workflows)

Use Start/End Frame with Omni Reference for `@PRODUCT_REFERENCE`: Start Frame shows the unlit brass lamp in cool `5800K` blue hour; End Frame shows the same lamp glowing warmly (`2400K`) across travertine and walnut paneling. Animate a slow 50mm 15-degree arc (`0–10s`) with a smooth dimmer bloom at `2.2s`, holding steady on the warm centerpiece through `10s`.

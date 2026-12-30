# Scene 2 Prompt (`2.50–7.00s`) — UG-001: 10-Second Skincare Serum UGC — Objection-Buster Hook

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 1 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Bright sunlit modern bathroom mirror counter.; camera framing comes from this prompt).
- `@PRODUCT_REFERENCE`: Hero product geometry, finish, and label lock (Glass dropper skincare serum bottle. Controls silhouette and label only.).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** Sunlit bathroom counter with soft tiled wall behind; `@PRODUCT_REFERENCE` held steadily in right hand with label facing camera in Shots 1 and 3.
- **Prop Continuity:** Exact same `@PRODUCT_REFERENCE` bottle; zero extra bottles or disappearing dropper caps.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic organic UGC aesthetic, natural morning window light, crisp skin pores and fabric texture, zero overly airbrushed CGI glow. Palette: warm cream tile (`#F2EDE4`), soft daylight skin tones, amber serum (`#D9A441`). Camera/Optics: Shots 1 & 3: 50mm eye-level selfie-distance MCU. Shot 2: 85mm macro skin/dropper close-up. Hard editorial cuts at `2.50s` and `7.00s`. Lighting: Bright diffused morning window daylight (`5200K`) from camera-left with soft white tile bounce on camera-right.

**ACTING TASK:**
- **DIRECTION:** Execute Scene 2 (Duration: 4.5 seconds. Description: 85mm close-up of hand applying one clear serum drop onto back of hand/cheek with glistening hydration sheen. `END STATE`: Smooth glowing skin texture. HARD CUT.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **2.50–7.00s — SCENE 2 BEAT:** Duration: 4.5 seconds. Description: 85mm close-up of hand applying one clear serum drop onto back of hand/cheek with glistening hydration sheen. `END STATE`: Smooth glowing skin texture. HARD CUT.
- **MOTION PROGRESSION:** - **Physics:** Liquid serum drop holds cohesive viscosity on skin before spreading into a natural dewy sheen; cotton tee creases naturally; 5-finger grip holds bottle steadily without warping label.
- **0.00–2.50s — HOOK:** `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` near shoulder, speaking in `@VOICE_REFERENCE`: *"I thought this serum was total hype until week two."* `END STATE`: Natural beat. HARD CUT.
- **2.50–7.00s — BODY DEMO:** 85mm close-up applying one golden drop onto skin, spreading cleanly into a hydrated glow: *"Zero stickiness, and my skin barrier actually feels calm."* `END STATE`: Dewy skin sheen. HARD CUT.
- **7.00–10.00s — CTA:** Back to 50mm MCU, warm smile: *"Grab yours from the link below before it sells out."* `END STATE`: Relaxed smile held through `10.00s`.
- **END STATE:** Clean, stable composition at `7.00s` ready for a hard editorial cut / `@PREVIOUS_SCENE_LAST_FRAME` handoff to the next scene.

**PHYSICS & CONTINUITY LOCK:**
1. Identical `@PERSON_REFERENCE` face and sage tee in Shots 1 and 3.
2. Rigid `@PRODUCT_REFERENCE` bottle and legible front label.
3. Natural 5-finger hand anatomy in Shot 2 texture demo.
4. Zero airbrushed plastic skin and zero studio grey backdrop bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Raw `@VOICE_REFERENCE` conversational audio (`0.2–2.4s`, `2.7–6.8s`, `7.2–9.7s`) + quiet bathroom room tone. No music, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (Wan 2.1 / Wan 2.2 I2V + external `@VOICE_REFERENCE` lip-sync)

[Shot 1 — 2.5s I2V] Anchor `@PERSON_REFERENCE` in a sage cotton tee holding `@PRODUCT_REFERENCE` in a bright sunlit bathroom (`@LOCATION_REFERENCE`); exclude studio grey backdrop. 50mm eye-level MCU, soft morning window light, natural blink cadence while speaking casually. [Shot 2 — 4.5s I2V] 85mm macro close-up of a single golden serum drop spreading smoothly on skin into a natural dewy sheen. [Shot 3 — 3s I2V] Return to 50mm MCU smiling naturally beside the bottle. Negative prompt: plastic airbrushed skin, warped bottle label, deformed fingers, studio backdrop.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE` (face/hair/build only); `@PRODUCT_REFERENCE` (serum bottle); `@LOCATION_REFERENCE` (sunlit bathroom); `@VOICE_REFERENCE` (cloned voice).
[0.00–2.50s — SHOT 1] 50mm selfie-distance MCU in sunlit bathroom; `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` and speaks in `@VOICE_REFERENCE`: *"I thought this serum was total hype until week two."* HARD CUT.
[2.50–7.00s — SHOT 2] 85mm close-up applying one serum drop onto skin with natural dewy sheen: *"Zero stickiness, and my skin barrier actually feels calm."* HARD CUT.
[7.00–10.00s — SHOT 3] 50mm MCU smiling naturally beside `@PRODUCT_REFERENCE`: *"Grab yours from the link below before it sells out."* END STATE: Natural smile through 10.00s.
AUDIO: `@VOICE_REFERENCE` + quiet room tone. No music, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@PRODUCT_REFERENCE` (Omni Reference) in a sunlit bathroom (exclude studio grey backdrop). Shot 1 (0–2.5s): 50mm MCU holding bottle casually and speaking hook. Shot 2 (2.5–7s): 85mm close-up applying one drop onto skin with dewy sheen. Shot 3 (7–10s): 50mm MCU warm closing smile beside bottle, synced to `@VOICE_REFERENCE`.

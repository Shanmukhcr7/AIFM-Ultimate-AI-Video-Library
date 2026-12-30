# Scene 2 Prompt (`5.00–10.00s`) — PC-003: Wireless ANC Headphones — Subway Roar to Studio Silence

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 1 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Underground metro platform.; camera framing comes from this prompt).
- `@PRODUCT_REFERENCE`: Hero product geometry, finish, and label lock (Matte-black over-ear wireless ANC headphones. Controls earcup shape, headband, and metallic hinge details only.).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** `@PERSON_REFERENCE` centered on the metro platform facing 3/4 toward camera; train tracks behind him (`background`); overhead fluorescent tubes in Shot 1 shifting to warm bokeh background in Shot 2.
- **Prop Continuity:** Exact same `@PRODUCT_REFERENCE` matte-black headphones held in both hands (`0–4.5s`) and worn cleanly over both ears (`4.5–15s`).

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic contemporary tech commercial, ARRI Alexa 35 aesthetic. Palette shifts from harsh cool metro cyan-grey (`#2A3B42` / `#8FA8B0`) in Shot 1 to warm calm charcoal-amber (`#1C1B1A` / `#D9A76A`) in Shots 2–3. Camera/Optics: Shot 1: 35mm lens, subtle natural handheld energy. Shot 2: 75mm portrait lens, rock-steady gimbal dolly-in. Shot 3: 85mm detail close-up on the earcup. Hard cuts at `5.00s` and `10.00s`. Lighting: Shot 1: Cool `5800K` flickering metro fluorescent key + streaks of passing train headlights. Shots 2–3: Soft warm `3400K` practical rim light sculpting the matte-black headphone silhouette.

**ACTING TASK:**
- **DIRECTION:** Execute Scene 2 (Duration: 5 seconds. Description: 75mm calm stabilized dolly-in on `@PERSON_REFERENCE`; background commuters and train lights soften into serene slow-motion bokeh as his tense brow relaxes. `END STATE`: Calm eye-level portrait with headphones seated naturally. HARD CUT.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **5.00–10.00s — SCENE 2 BEAT:** Duration: 5 seconds. Description: 75mm calm stabilized dolly-in on `@PERSON_REFERENCE`; background commuters and train lights soften into serene slow-motion bokeh as his tense brow relaxes. `END STATE`: Calm eye-level portrait with headphones seated naturally. HARD CUT.
- **MOTION PROGRESSION:** - **Physics:** Overcoat collar creases naturally under headphone placement; soft leather earpads compress slightly against hair/temples; natural exhale shoulder drop at `5.5s`.
- **0.00–5.00s — SHOT 1 (THE CHAOS):** Metro train blurs behind `@PERSON_REFERENCE`; he lifts `@PRODUCT_REFERENCE` with both hands and places them cleanly over his ears by `4.80s`. `END STATE`: Earcups seated flush over ears. HARD CUT.
- **5.00–10.00s — SHOT 2 (THE SILENCE):** Stabilized 75mm dolly-in; background motion slows into dreamy bokeh as he exhales, shoulders relax, and his expression turns peaceful. `END STATE`: Serene MCU portrait. HARD CUT.
- **10.00–15.00s — SHOT 3 (THE DETAIL HERO):** 85mm close-up panning gently along the matte-black earcup and brushed metal hinge, holding steady through `15.00s`. `END STATE`: Crisp hero headphone detail.
- **END STATE:** Clean, stable composition at `10.00s` ready for a hard editorial cut / `@PREVIOUS_SCENE_LAST_FRAME` handoff to the next scene.

**PHYSICS & CONTINUITY LOCK:**
1. Identical `@PERSON_REFERENCE` face and charcoal overcoat across all 15 seconds.
2. Exact `@PRODUCT_REFERENCE` headphone geometry (never morphing into earbuds or wired headphones).
3. Natural 5-finger hand placement when lifting headphones (`0–4.5s`).
4. No studio grey backdrop bleed and no CGI shine.

**AUDIO — RAW PRODUCTION SOUND:**
`0.00–5.00s`: Loud metro train screech, air brakes, platform hubbub. At `5.00s`: Instant hard cut to near-total vacuum silence with only a subtle calm exhale and faint warm low-end room tone. No music, no narrator, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (Wan 2.1 / Wan 2.2 I2V workflows chained via `@PREVIOUS_SCENE_LAST_FRAME`)

[Shot 1 — 5s I2V] Anchor `@PERSON_REFERENCE` in a charcoal overcoat on a busy metro platform (`@LOCATION_REFERENCE`); do not inherit studio sheet backdrop. 35mm MCU with passing metro train lights behind him; he lifts `@PRODUCT_REFERENCE` matte-black over-ear headphones with both hands and seats them cleanly over his ears by 4.8s. Negative prompt: deformed hands, headphone morphing, studio backdrop, flickering face. (Chain Shot 2 at 75mm stabilized dolly-in with serene exhale and Shot 3 at 85mm earcup detail using `@PREVIOUS_SCENE_LAST_FRAME`.)

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & audio-visual workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE` (face/hair/build only); `@PRODUCT_REFERENCE` (matte-black ANC headphones); `@LOCATION_REFERENCE` (metro platform).
[0.00–5.00s — SHOT 1] 35mm MCU on roaring metro platform in cool `5800K` light; `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` and seats earcups over both ears. END STATE: Headphones seated cleanly. HARD CUT.
[5.00–10.00s — SHOT 2] 75mm stabilized dolly-in; background softens into warm `3400K` slow-motion bokeh as `@PERSON_REFERENCE` exhales and relaxes. END STATE: Peaceful MCU portrait. HARD CUT.
[10.00–15.00s — SHOT 3] 85mm close-up along the matte-black earcup and brushed metal hinge, held steady through 15.00s.
AUDIO: Loud metro train screech 0–5s cutting instantaneously to vacuum-quiet stillness and a soft exhale at 5.00s. No music, no narrator, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@PRODUCT_REFERENCE` (Omni Reference). Shot 1 (0–5s): 35mm metro platform MCU as he places the matte-black ANC headphones onto his head. Shot 2 (5–10s): Stabilized 75mm dolly-in as background blurs into calm warm bokeh and his shoulders relax. Shot 3 (10–15s): 85mm close-up hero detail of the headphone earcup and hinge.

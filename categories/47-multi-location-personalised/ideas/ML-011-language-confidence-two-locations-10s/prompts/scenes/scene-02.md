# Scene 2 Prompt (`5.00–10.00s`) — ML-011: 10-Second 2-Location Language & Speaking Confidence Reel

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 1 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@OUTFIT_REFERENCE`: Exact wardrobe lock (Olive trench coat over black turtleneck.).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Home Study Desk + London Brick Street.; camera framing comes from this prompt).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** `@PERSON_REFERENCE` centered at identical 65mm chest-up height in both shots.
- **Prop Continuity:** Exact same olive trench and black turtleneck across both locations.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic modern education cinema, ARRI Alexa 35 aesthetic. Palette: warm study amber (`#C89248`), olive trench (`#4B533E`), and cool London brick/sky (`#5B646D`). Camera/Optics: 65mm portrait lens at eye level (`Shot 1` locked; `Shot 2` smooth gimbal follow). Hard cut at `5.00s`. Lighting: Shot 1: Warm `3200K` study lamp key. Shot 2: Soft `5600K` overcast London daylight.

**ACTING TASK:**
- **DIRECTION:** Execute Scene 2 (Duration: 5 seconds. Description: London Brick Street — Identical 65mm MCU walking calmly in crisp overcast daylight. `END STATE`: Confident smile through `10.00s`.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **5.00–10.00s — SCENE 2 BEAT:** Duration: 5 seconds. Description: London Brick Street — Identical 65mm MCU walking calmly in crisp overcast daylight. `END STATE`: Confident smile through `10.00s`.
- **MOTION PROGRESSION:** - **Physics:** Trench collar sits naturally; slight street breeze stirs hair gently in Shot 2.
- **0.00–5.00s — STUDY DESK:** *"Practicing alone in your room feels safe..."* HARD CUT.
- **5.00–10.00s — LONDON STREET:** *"...but real fluency happens out here. Join our speaking cohort."* `END STATE`: Warm confident smile through `10.00s`.
- **END STATE:** Clean, stable composition at `10.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Identical `@PERSON_REFERENCE` face and olive trench across both shots.
2. Zero studio grey backdrop bleed and zero distorted background pedestrians.

**AUDIO — RAW PRODUCTION SOUND:**
Continuous `@VOICE_REFERENCE` dialogue (`0.3–9.6s`) + quiet study tone cutting to subtle city street air (`5–10s`). No music, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (2x 5s I2V clips + `@VOICE_REFERENCE` lip-sync)

[Shot 1 — 5s I2V] 65mm eye-level MCU of `@PERSON_REFERENCE` in an olive trench over black turtleneck at a warm study desk (`@LOCATION_REFERENCE`); exclude studio backdrop. [Shot 2 — 5s I2V] Identical 65mm scale walking calmly on a London brick street in soft `5600K` daylight, ending on a confident smile. Negative prompt: outfit change, scale jump, facial morphing, studio grey backdrop.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (olive trench + black turtleneck); `@VOICE_REFERENCE` (cloned voice).
[0.00–5.00s — SHOT 1 DESK] 65mm MCU: *"Practicing alone in your room feels safe..."* HARD CUT.
[5.00–10.00s — SHOT 2 LONDON] 65mm gimbal follow: *"...but real fluency happens out here. Join our speaking cohort."* END STATE: Smile through 10.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across two 5s 65mm MCU clips: Home Study Desk (`0–5s`) -> London Street walk (`5–10s`), synced to `@VOICE_REFERENCE`.

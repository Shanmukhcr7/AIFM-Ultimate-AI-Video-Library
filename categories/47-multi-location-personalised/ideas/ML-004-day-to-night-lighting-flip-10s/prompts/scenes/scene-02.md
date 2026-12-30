# Scene 2 Prompt (`5.00–10.00s`) — ML-004: 10-Second Day-to-Night Lighting & Location Flip

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 1 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@OUTFIT_REFERENCE`: Exact wardrobe lock (Navy crewneck sweater.).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Morning Desk + Evening Rooftop Terrace.; camera framing comes from this prompt).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** `@PERSON_REFERENCE` centered at identical 75mm chest-up height in both shots.
- **Prop Continuity:** Exact same navy crewneck sweater across both shots.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic creator cinema, ARRI Alexa 35 aesthetic, sharp color temperature contrast (`5600K` morning crispness -> `2800K` warm evening bokeh). Camera/Optics: 75mm eye-level MCU locked in both shots. Hard cut at `5.00s`. Lighting: Shot 1: Cool-neutral `5600K` morning window key. Shot 2: Warm `2800K` rooftop string-light rim + soft frontal fill.

**ACTING TASK:**
- **DIRECTION:** Execute Scene 2 (Duration: 5 seconds. Description: Evening Rooftop Terrace — 75mm eye-level MCU in warm `2800K` string-light bokeh. `END STATE`: Relaxed smile held through `10.00s`.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **5.00–10.00s — SCENE 2 BEAT:** Duration: 5 seconds. Description: Evening Rooftop Terrace — 75mm eye-level MCU in warm `2800K` string-light bokeh. `END STATE`: Relaxed smile held through `10.00s`.
- **MOTION PROGRESSION:** - **Physics:** Natural breathing, sweater creases, gentle evening breeze on hair in Shot 2.
- **0.00–5.00s — MORNING DESK:** *"What you build quietly at 8 AM..."* HARD CUT.
- **5.00–10.00s — EVENING ROOFTOP:** *"...is what gives you freedom by 8 PM."* `END STATE`: Warm smile through `10.00s`.
- **END STATE:** Clean, stable composition at `10.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Identical `@PERSON_REFERENCE` face and navy sweater across both shots.
2. Identical 75mm chest-up framing height.
3. Zero studio grey backdrop bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Continuous `@VOICE_REFERENCE` dialogue (`0.4–4.6s`, `5.2–9.4s`) + subtle room tone shift. No music, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (2x 5s I2V clips + `@VOICE_REFERENCE` lip-sync)

[Shot 1 — 5s I2V] 75mm eye-level MCU of `@PERSON_REFERENCE` in a navy crewneck sweater at a bright `5600K` morning studio desk (`@LOCATION_REFERENCE`); exclude studio backdrop. [Shot 2 — 5s I2V] Identical 75mm scale on a warm `2800K` evening rooftop terrace with soft string-light bokeh, ending on a relaxed smile. Negative prompt: outfit change, scale jump, facial morphing, studio grey backdrop.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (navy sweater); `@VOICE_REFERENCE` (cloned voice).
[0.00–5.00s — SHOT 1 MORNING] 75mm MCU at bright `5600K` desk: *"What you build quietly at 8 AM..."* HARD CUT.
[5.00–10.00s — SHOT 2 EVENING] Identical 75mm MCU on `2800K` warm rooftop terrace: *"...is what gives you freedom by 8 PM."* END STATE: Smile through 10.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across two 5s 75mm MCU clips: Morning `5600K` Desk (`0–5s`) -> Evening `2800K` Rooftop (`5–10s`), synced to `@VOICE_REFERENCE`.

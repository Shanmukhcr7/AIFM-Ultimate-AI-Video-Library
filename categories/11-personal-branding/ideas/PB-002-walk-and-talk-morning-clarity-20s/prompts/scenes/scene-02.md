# Scene 2 Prompt (`10.00–20.00s`) — PB-002: Walk-and-Talk Morning Clarity — 20-Second Founder Story

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 1 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@OUTFIT_REFERENCE`: Exact wardrobe lock (Crisp olive-linen overshirt over white tee and dark chinos.).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Sunlit tree-lined boulevard + outdoor sidewalk cafe table.; camera framing comes from this prompt).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** Shot 1: Wide sunlit sidewalk lined with dappled green trees behind `@PERSON_REFERENCE`. Shot 2: Small round bistro table with one white espresso cup stationary on lower-right corner.
- **Prop Continuity:** Exact same olive-linen overshirt and white tee across both shots.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic modern lifestyle documentary, ARRI Alexa 35 aesthetic, warm golden morning grade (`#E8B974` sunlight, `#3F523A` olive linen, `#262A2C` charcoal shadows). Camera/Optics: Shot 1: 50mm gimbal backward tracking shot keeping chest-up portrait scale steady. Shot 2: 75mm eye-level locked-off MCU. Hard cut at `10.00s`. Lighting: Warm golden-hour morning sun (`3500K`) raking from back-right as hair/shoulder rim light, with soft natural open-sky fill across the face.

**ACTING TASK:**
- **DIRECTION:** Execute Scene 2 (Duration: 10 seconds. Description: 75mm seated eye-level MCU at a small cafe table as `@PERSON_REFERENCE` delivers the core takeaway and calm closing line. `END STATE`: Relaxed smile held through `20.00s`.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **10.00–20.00s — SCENE 2 BEAT:** Duration: 10 seconds. Description: 75mm seated eye-level MCU at a small cafe table as `@PERSON_REFERENCE` delivers the core takeaway and calm closing line. `END STATE`: Relaxed smile held through `20.00s`.
- **MOTION PROGRESSION:** - **Physics:** Natural walking shoulder cadence and linen overshirt drape reacting to morning breeze (`0–10s`); relaxed seated posture shift (`10–20s`).
- **0.00–10.00s — SHOT 1 (WALK & HOOK):** `@PERSON_REFERENCE` walks steadily toward camera speaking in `@VOICE_REFERENCE`: *"Three years ago I worked twelve hours a day and still felt stuck. Turns out I wasn't lazy—I just had zero clarity on what actually moved the needle."* `END STATE`: Natural mid-step beat. HARD CUT.
- **10.00–20.00s — SHOT 2 (CAFE TAKEAWAY):** Seated at cafe table, 75mm MCU: *"Now I protect two quiet hours every morning before opening a single message. Save this if your calendar owns your day."* `END STATE`: Warm, composed smile held through `20.00s`.
- **END STATE:** Clean, stable composition at `20.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Identical `@PERSON_REFERENCE` face and `@OUTFIT_REFERENCE` across both locations.
2. Zero studio grey backdrop bleed.
3. Zero backward-walking trip artifacts or distorted background pedestrians.
4. Keep hands below face level at all times.

**AUDIO — RAW PRODUCTION SOUND:**
Raw `@VOICE_REFERENCE` dialogue synced cleanly across `0.4–9.5s` and `10.4–19.2s`, paired with faint morning birdsong and soft street breeze (`0–10s`) shifting to quiet cafe patio air (`10–20s`). No music, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (2x 10s I2V clips + external `@VOICE_REFERENCE` lip-sync)

[Shot 1 — 10s I2V] Anchor `@PERSON_REFERENCE` in `@OUTFIT_REFERENCE` (olive linen overshirt) on a sunlit tree-lined avenue (`@LOCATION_REFERENCE`); exclude studio sheet backdrop. 50mm eye-level gimbal backward tracking shot as he walks toward camera in golden morning rim light, speaking naturally with relaxed shoulder sway and blink cadence. Negative prompt: facial morphing, outfit color change, deformed pedestrians, studio backdrop. [Shot 2 — 10s I2V] Seated at an outdoor cafe table in 75mm MCU, speaking calmly with a warm closing smile.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE` (face/hair/build only); `@OUTFIT_REFERENCE` (olive-linen overshirt); `@VOICE_REFERENCE` (cloned voice).
[0.00–10.00s — SHOT 1] 50mm eye-level gimbal tracking backward on a sunlit tree-lined avenue; `@PERSON_REFERENCE` walks toward camera speaking in `@VOICE_REFERENCE`: *"Three years ago I worked twelve hours a day and still felt stuck. Turns out I wasn't lazy—I just had zero clarity on what actually moved the needle."* END STATE: Natural stride. HARD CUT.
[10.00–20.00s — SHOT 2] 75mm locked MCU at an outdoor cafe table with one espresso cup; `@PERSON_REFERENCE` speaks calmly: *"Now I protect two quiet hours every morning before opening a single message. Save this if your calendar owns your day."* END STATE: Calm smile through 20.00s.
AUDIO: `@VOICE_REFERENCE` + faint morning ambience. No music, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE`. Shot 1 (0–10s): 50mm backward gimbal tracking along a golden-hour tree-lined avenue while walking and speaking naturally. Shot 2 (10–20s): 75mm seated cafe table MCU delivering the closing takeaway with a warm smile. Sync to `@VOICE_REFERENCE`.

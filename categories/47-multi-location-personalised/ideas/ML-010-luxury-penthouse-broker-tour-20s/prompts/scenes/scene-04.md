# Scene 4 Prompt (`15.00–20.00s`) — ML-010: 20-Second Real Estate Broker — Luxury Penthouse Tour

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 3 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@OUTFIT_REFERENCE`: Exact wardrobe lock (Tailored navy wool blazer over crisp white shirt.).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (4 penthouse spaces (Foyer, Living Room, Marble Kitchen, Sunset Terrace).; camera framing comes from this prompt).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** `@PERSON_REFERENCE` positioned slightly left-of-center (`Shots 1–3`) so architecture opens cleanly on the right; centered in Shot 4.
- **Prop Continuity:** Identical navy blazer and white shirt across all 4 rooms.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic architectural luxury commercial, ARRI Alexa 35 aesthetic. Palette: navy blazer (`#1D293B`), cream travertine (`#E2D9CB`), and golden skyline (`#E8B064`). Camera/Optics: Shots 1–3: 50mm eye-level medium shot. Shot 4: 65mm eye-level MCU. Hard cuts at `5.00s`, `10.00s`, and `15.00s`. Lighting: Consistent architectural daylight (`5000K` indoor rooms -> `3400K` golden sunset terrace) with soft frontal fill on face.

**ACTING TASK:**
- **DIRECTION:** Execute Scene 4 (Duration: 5 seconds. Description: Sunset Sky Terrace — 65mm MCU in golden-hour skyline glow. `END STATE`: Warm confident smile through `20.00s`.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **15.00–20.00s — SCENE 4 BEAT:** Duration: 5 seconds. Description: Sunset Sky Terrace — 65mm MCU in golden-hour skyline glow. `END STATE`: Warm confident smile through `20.00s`.
- **MOTION PROGRESSION:** - **Physics:** Tailored navy blazer drapes crisply; slight coastal/rooftop breeze stirs hair gently in Shot 4.
- **0.00–5.00s — FOYER:** *"Most penthouses sell views—this one sells space."* HARD CUT.
- **5.00–10.00s — LIVING ROOM:** *"Twenty-foot ceilings over the skyline..."* HARD CUT.
- **10.00–15.00s — KITCHEN:** *"...a full travertine chef's kitchen..."* HARD CUT.
- **15.00–20.00s — TERRACE:** *"...and sunsets like this. DM 'TOUR' for a private showing."* `END STATE`: Confident smile through `20.00s`.
- **END STATE:** Clean, stable composition at `20.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Identical `@PERSON_REFERENCE` face and navy blazer across all 4 spaces.
2. Straight architectural verticals; zero studio grey backdrop bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Continuous `@VOICE_REFERENCE` dialogue (`0.3–19.5s`) + subtle architectural room tone. No music, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (4x 5s I2V clips + `@VOICE_REFERENCE` lip-sync)

[4x 5s I2V clips anchored on `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE`, excluding studio backdrop] Shot 1: Marble foyer 50mm medium shot. Shot 2: Double-height living room. Shot 3: Travertine chef's kitchen. Shot 4: Sunset sky terrace 65mm MCU in `3400K` golden light, ending on a warm smile. Negative prompt: outfit change, warped architecture, facial morphing, studio grey backdrop.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (navy blazer); `@VOICE_REFERENCE` (cloned voice).
[0.00–5.00s — SHOT 1 FOYER] 50mm medium shot: *"Most penthouses sell views—this one sells space."* HARD CUT.
[5.00–10.00s — SHOT 2 LIVING] 50mm: *"Twenty-foot ceilings over the skyline..."* HARD CUT.
[10.00–15.00s — SHOT 3 KITCHEN] 50mm: *"...a full travertine chef's kitchen..."* HARD CUT.
[15.00–20.00s — SHOT 4 TERRACE] 65mm MCU: *"...and sunsets like this. DM 'TOUR' for a private showing."* END STATE: Smile through 20.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across 4 sequential 5s clips: Marble Foyer -> Living Room -> Chef's Kitchen -> Sunset Terrace, synced to `@VOICE_REFERENCE`.

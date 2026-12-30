# Scene 2 Prompt (`5.00–10.00s`) — ML-001: 20-Second 4-Location Personal Brand Authority Jump

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 1 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@OUTFIT_REFERENCE`: Exact wardrobe lock (Crisp black tailored overshirt over white tee. Locked across all 4 locations for continuity.).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (4 location anchors (Cafe Patio, City Street, Glass Office, Golden-Hour Rooftop).; camera framing comes from this prompt).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** `@PERSON_REFERENCE` centered horizontally in chest-up 65mm framing across all 4 shots so eye-line height stays pixel-consistent across hard cuts.
- **Prop Continuity:** Exact same black overshirt and white tee in every shot; zero outfit or hairstyle changes.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic modern creator cinema, ARRI Alexa 35 portrait aesthetic, unified natural skin-tone grade across changing backgrounds (`#202225` black overshirt, warm natural skin tones). Camera/Optics: 65mm portrait lens at eye level across all 4 locations (`Shots 1, 3, 4` locked; `Shot 2` smooth gimbal follow). Hard editorial cuts at `5.00s`, `10.00s`, and `15.00s`. Lighting: Consistent soft frontal key exposure on `@PERSON_REFERENCE`'s face across all 4 locations, with location-specific rim/background light (`5200K` cafe -> `5500K` street -> `4800K` office -> `3300K` golden rooftop).

**ACTING TASK:**
- **DIRECTION:** Execute Scene 2 (Duration: 5 seconds. Description: Location 2 (Sunlit City Street) — 65mm gimbal follow at identical chest-up scale; `@PERSON_REFERENCE` walks steadily delivering Point 1. `END STATE`: Natural forward stride. HARD CUT.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **5.00–10.00s — SCENE 2 BEAT:** Duration: 5 seconds. Description: Location 2 (Sunlit City Street) — 65mm gimbal follow at identical chest-up scale; `@PERSON_REFERENCE` walks steadily delivering Point 1. `END STATE`: Natural forward stride. HARD CUT.
- **MOTION PROGRESSION:** - **Physics:** Overshirt fabric folds naturally with subtle shoulder movement and walking stride (`Shot 2`); hair reacts gently to outdoor breeze (`Shots 2 & 4`).
- **0.00–5.00s — LOCATION 1 (CAFE PATIO):** Speaking in `@VOICE_REFERENCE`: *"Most creators lose viewers in three seconds because their background never moves."* `END STATE`: Slight rightward gesture. HARD CUT.
- **5.00–10.00s — LOCATION 2 (CITY STREET):** Walking toward gimbal at identical 65mm scale: *"You don't need a bigger budget—you just need visual resets every few seconds."* `END STATE`: Steady stride. HARD CUT.
- **10.00–15.00s — LOCATION 3 (GLASS OFFICE):** Standing by sunlit office glass: *"Lock your character sheet and outfit once, then swap the world behind you."* `END STATE`: Calm nod. HARD CUT.
- **15.00–20.00s — LOCATION 4 (GOLDEN ROOFTOP):** Warm sunset rim light: *"Save this workflow and build your multi-location reel tonight."* `END STATE`: Confident smile through `20.00s`.
- **END STATE:** Clean, stable composition at `10.00s` ready for a hard editorial cut / `@PREVIOUS_SCENE_LAST_FRAME` handoff to the next scene.

**PHYSICS & CONTINUITY LOCK:**
1. Identical `@PERSON_REFERENCE` face, hairline, and `@OUTFIT_REFERENCE` across all 4 locations.
2. Consistent 65mm chest-up scale and eye-line height across all cuts.
3. Zero studio grey backdrop bleed and zero deformed hands.

**AUDIO — RAW PRODUCTION SOUND:**
Continuous `@VOICE_REFERENCE` dialogue track (`0.2–4.8s`, `5.2–9.8s`, `10.2–14.8s`, `15.2–19.6s`) + subtle location room-tone shifts. No music, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (4x 5s I2V clips + continuous `@VOICE_REFERENCE` lip-sync)

[Generate 4x 5s I2V clips anchored on `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE`, excluding studio grey backdrop, all framed at 65mm eye-level chest-up scale] Shot 1: Sunlit cafe patio, speaking with slight rightward gesture. Shot 2: Sunlit city street, gimbal follow walking steadily. Shot 3: Minimalist glass office, speaking calmly. Shot 4: Golden-hour rooftop with warm `3300K` rim light, ending on a confident smile. Negative prompt: outfit color change, facial morphing, scale jump, studio grey backdrop, deformed fingers.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE` (face/hair/build only); `@OUTFIT_REFERENCE` (black overshirt over white tee); `@VOICE_REFERENCE` (cloned voice).
[0.00–5.00s — SHOT 1 CAFE PATIO] 65mm eye-level MCU: *"Most creators lose viewers in three seconds because their background never moves."* HARD CUT.
[5.00–10.00s — SHOT 2 CITY STREET] Identical 65mm scale walking toward gimbal: *"You don't need a bigger budget—you just need visual resets every few seconds."* HARD CUT.
[10.00–15.00s — SHOT 3 GLASS OFFICE] 65mm MCU by sunlit glass: *"Lock your character sheet and outfit once, then swap the world behind you."* HARD CUT.
[15.00–20.00s — SHOT 4 ROOFTOP] 65mm MCU in golden sunset rim light: *"Save this workflow and build your multi-location reel tonight."* END STATE: Smile through 20.00s.
AUDIO: Continuous `@VOICE_REFERENCE` track. No music, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across 4 sequential 5s 65mm chest-up clips (exclude studio grey backdrop): Shot 1 Cafe Patio -> Shot 2 City Street walk -> Shot 3 Glass Office -> Shot 4 Golden-Hour Rooftop. Keep eye-line height identical across cuts and sync to `@VOICE_REFERENCE`.

# Scene 2 Prompt (`5.00–10.00s`) — ML-019: 10-Second Weather & Outfit Swap — Rainy Street to Sunny Terrace

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 1 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@OUTFIT_REFERENCE`: Exact wardrobe lock ((Look 1): Dark charcoal wool coat. (Look 2): Crisp cream linen shirt.).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Rainy City Street + Sunlit Mediterranean Terrace.; camera framing comes from this prompt).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** `@PERSON_REFERENCE` centered at identical 65mm eye-line height in both shots.
- **Prop Continuity:** Clean intentional outfit swap at `5.00s` (charcoal wool coat -> cream linen shirt).

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic travel-lifestyle cinema, ARRI Alexa 35 aesthetic. Palette flips from cool rainy slate (`#2B3640`) to warm Mediterranean gold (`#E8C078`) and cream linen (`#F2ECE0`). Camera/Optics: 65mm portrait lens locked at eye level across both shots. Hard cut at `5.00s`. Lighting: Shot 1: Cool `5800K` rainy overcast daylight. Shot 2: Warm `3600K` golden coastal sunlight.

**ACTING TASK:**
- **DIRECTION:** Execute Scene 2 (Duration: 5 seconds. Description: Sunlit Mediterranean Terrace — Identical 65mm MCU in warm `3600K` golden sunlight wearing cream linen shirt. `END STATE`: Bright relaxed smile through `10.00s`.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **5.00–10.00s — SCENE 2 BEAT:** Duration: 5 seconds. Description: Sunlit Mediterranean Terrace — Identical 65mm MCU in warm `3600K` golden sunlight wearing cream linen shirt. `END STATE`: Bright relaxed smile through `10.00s`.
- **MOTION PROGRESSION:** - **Physics:** Raindrops fall gently behind Shot 1 (dry under awning); warm coastal breeze stirs cream linen collar slightly in Shot 2.
- **0.00–5.00s — RAINY STREET:** *"Yesterday it was nine degrees and pouring..."* HARD CUT.
- **5.00–10.00s — SUNNY TERRACE:** *"...today I'm not checking the forecast. Happy Friday."* `END STATE`: Bright smile through `10.00s`.
- **END STATE:** Clean, stable composition at `10.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Identical `@PERSON_REFERENCE` face and hairstyle across both shots.
2. Zero studio grey backdrop bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Continuous `@VOICE_REFERENCE` dialogue (`0.3–9.5s`) + light city rain (`0–5s`) cutting cleanly to warm coastal breeze (`5–10s`). No music, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (2x 5s I2V clips + `@VOICE_REFERENCE` lip-sync)

[Shot 1 — 5s I2V] 65mm eye-level MCU of `@PERSON_REFERENCE` in a charcoal wool coat on a rainy overcast city street (`5800K`); exclude studio backdrop. [Shot 2 — 5s I2V] Identical 65mm scale wearing a crisp cream linen shirt on a sunlit Mediterranean terrace (`3600K`), ending on a bright smile. Negative prompt: facial morphing, scale jump, distorted background buildings, studio grey backdrop.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (Shot 1: charcoal wool coat; Shot 2: cream linen shirt); `@VOICE_REFERENCE` (cloned voice).
[0.00–5.00s — SHOT 1 RAIN] 65mm MCU in cool `5800K` rain mist: *"Yesterday it was nine degrees and pouring..."* HARD CUT.
[5.00–10.00s — SHOT 2 SUN] Identical 65mm MCU in warm `3600K` terrace sun: *"...today I'm not checking the forecast. Happy Friday."* END STATE: Smile through 10.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) across two 5s 65mm MCU clips: Rainy Street in charcoal wool coat (`0–5s`) -> Sunlit Terrace in cream linen shirt (`5–10s`), synced to `@VOICE_REFERENCE`.

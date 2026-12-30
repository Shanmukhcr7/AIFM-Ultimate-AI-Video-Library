# Scene 3 Prompt (`14.00–20.00s`) — ML-005: 20-Second Luxury Property & Travel Host Walkthrough

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@OUTFIT_REFERENCE`: Exact wardrobe lock (Tailored sand-beige linen blazer over white shirt.).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (3 luxury hospitality spaces (Lobby, Balcony, Pool Deck).; camera framing comes from this prompt).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** `@PERSON_REFERENCE` positioned slightly left-of-center in Shots 1–2 so architecture/ocean opens cleanly on the right; centered in Shot 3 MCU.
- **Prop Continuity:** Exact same sand-beige linen blazer and white shirt across all 3 spaces.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic luxury hospitality commercial, ARRI Alexa 35 aesthetic, warm limestone (`#D9D0C1`), azure sea (`#2B7A9B`), and twilight amber (`#E09A48`). Camera/Optics: Shots 1 & 2: 50mm eye-level medium shot with gentle 5% dolly-in. Shot 3: 65mm eye-level MCU. Hard cuts at `7.00s` and `14.00s`. Lighting: Shot 1: Soft architectural daylight (`5000K`). Shot 2: Bright coastal afternoon sun (`5400K`). Shot 3: Warm twilight pool lantern glow (`2900K`) + soft fill.

**ACTING TASK:**
- **DIRECTION:** Execute Scene 3 (Duration: 6 seconds. Description: Twilight Pool Deck — 65mm MCU beside warm glowing pool lanterns delivering the booking CTA. `END STATE`: Warm inviting smile through `20.00s`.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **14.00–20.00s — SCENE 3 BEAT:** Duration: 6 seconds. Description: Twilight Pool Deck — 65mm MCU beside warm glowing pool lanterns delivering the booking CTA. `END STATE`: Warm inviting smile through `20.00s`.
- **MOTION PROGRESSION:** - **Physics:** Linen blazer drapes naturally; gentle coastal breeze stirs hair slightly in Shot 2; pool water ripples softly behind Shot 3.
- **0.00–7.00s — LOBBY:** *"Step inside where limestone warmth meets quiet coastal light."* HARD CUT.
- **7.00–14.00s — BALCONY:** *"Every suite opens directly onto uninterrupted ocean views..."* HARD CUT.
- **14.00–20.00s — POOL DECK:** *"...and evenings like this. Book your private stay below."* `END STATE`: Warm smile through `20.00s`.
- **END STATE:** Clean, stable composition at `20.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Identical `@PERSON_REFERENCE` face and sand-beige blazer across all 3 locations.
2. Zero warped architectural verticals and zero studio grey backdrop bleed.
3. Natural 5-finger gestures; hands stay below chin level.

**AUDIO — RAW PRODUCTION SOUND:**
Continuous `@VOICE_REFERENCE` dialogue (`0.3–19.5s`) + subtle lobby echo, soft ocean breeze (`7–14s`), and gentle evening water lap (`14–20s`). No music, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (3 chained I2V clips + `@VOICE_REFERENCE` lip-sync)

[3 I2V clips anchored on `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE`, excluding studio backdrop] Shot 1 (7s): Double-height limestone lobby, 50mm medium shot with gentle 5% dolly-in. Shot 2 (7s): Sea-view balcony in coastal breeze. Shot 3 (6s): Twilight infinity pool deck 65mm MCU with warm `2900K` lantern glow, ending on a welcoming smile. Negative prompt: warped architecture, outfit change, deformed hands, studio grey backdrop.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (sand-beige linen blazer); `@VOICE_REFERENCE` (cloned voice).
[0.00–7.00s — SHOT 1 LOBBY] 50mm medium shot: *"Step inside where limestone warmth meets quiet coastal light."* HARD CUT.
[7.00–14.00s — SHOT 2 BALCONY] 50mm coastal balcony: *"Every suite opens directly onto uninterrupted ocean views..."* HARD CUT.
[14.00–20.00s — SHOT 3 POOL DECK] 65mm MCU in warm `2900K` twilight: *"...and evenings like this. Book your private stay below."* END STATE: Warm smile through 20.00s.
AUDIO: Continuous `@VOICE_REFERENCE` + subtle room/ocean/pool ambience. No music, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across 3 sequential clips: Limestone Lobby (`0–7s`) -> Sea-View Balcony (`7–14s`) -> Twilight Pool Deck (`14–20s`), synced to `@VOICE_REFERENCE`.

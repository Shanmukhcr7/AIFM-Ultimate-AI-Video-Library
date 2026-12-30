# Scene 4 Prompt (`15.00–20.00s`) — ML-014: 20-Second Culinary Chef Origin — Market to Dining Table

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 3 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@OUTFIT_REFERENCE`: Exact wardrobe lock (Crisp matte-black chef jacket with rolled sleeves.).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (4 culinary spaces (Spice Market, Prep Kitchen, Wood-Fire Grill, Candlelit Dining Room).; camera framing comes from this prompt).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** `@PERSON_REFERENCE` centered in 65mm chest-up framing across all 4 locations.
- **Prop Continuity:** Identical matte-black chef jacket across all 4 shots.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic culinary documentary, ARRI Alexa 35 aesthetic. Palette: matte black chef jacket (`#1C1E20`), warm turmeric/saffron market tones (`#D99438`), wood-fire ember (`#E06D2B`), and `2800K` dining glow. Camera/Optics: 65mm spherical portrait lens across all 4 locations. Hard cuts at `5.00s`, `10.00s`, and `15.00s`. Lighting: Morning market sun (`4600K`) -> cool-neutral kitchen (`5000K`) -> warm fire glow (`3000K`) -> intimate candlelit dining (`2800K`).

**ACTING TASK:**
- **DIRECTION:** Execute Scene 4 (Duration: 5 seconds. Description: Candlelit Dining Room — 65mm MCU smiling warmly in `2800K` table light. `END STATE`: Welcoming chef smile through `20.00s`.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **15.00–20.00s — SCENE 4 BEAT:** Duration: 5 seconds. Description: Candlelit Dining Room — 65mm MCU smiling warmly in `2800K` table light. `END STATE`: Welcoming chef smile through `20.00s`.
- **MOTION PROGRESSION:** - **Physics:** Heavy cotton chef jacket creases naturally; subtle ember sparks/steam drift softly behind in Shot 3.
- **0.00–5.00s — MARKET:** *"Great food starts at six in the morning..."* HARD CUT.
- **5.00–10.00s — PREP:** *"...with fresh spices ground by hand..."* HARD CUT.
- **10.00–15.00s — GRILL:** *"...charred over live wood fire..."* HARD CUT.
- **15.00–20.00s — DINING ROOM:** *"...until it lands at your table tonight. Book below."* `END STATE`: Warm welcoming smile through `20.00s`.
- **END STATE:** Clean, stable composition at `20.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Identical `@PERSON_REFERENCE` face and matte-black chef jacket across all 4 locations.
2. Zero studio grey backdrop bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Continuous `@VOICE_REFERENCE` dialogue (`0.3–19.4s`) + subtle location ambience (market murmur -> kitchen prep -> soft fire crackle -> quiet dining room). No music, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (4x 5s I2V clips + `@VOICE_REFERENCE` lip-sync)

[4x 5s 65mm I2V clips anchored on `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE`, excluding studio backdrop] Shot 1: Morning spice market. Shot 2: Stainless prep kitchen. Shot 3: Wood-fire grill with warm ember bokeh behind. Shot 4: Candlelit dining room in `2800K` light, ending on a welcoming smile. Negative prompt: outfit change, facial morphing, deformed background diners, studio grey backdrop.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (matte-black chef jacket); `@VOICE_REFERENCE` (cloned voice).
[0.00–5.00s — SHOT 1 MARKET] 65mm MCU: *"Great food starts at six in the morning..."* HARD CUT.
[5.00–10.00s — SHOT 2 PREP] 65mm MCU: *"...with fresh spices ground by hand..."* HARD CUT.
[10.00–15.00s — SHOT 3 GRILL] 65mm MCU: *"...charred over live wood fire..."* HARD CUT.
[15.00–20.00s — SHOT 4 DINING] 65mm MCU: *"...until it lands at your table tonight. Book below."* END STATE: Smile through 20.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across 4 sequential 5s 65mm MCU clips: Spice Market -> Prep Kitchen -> Wood-Fire Grill -> Candlelit Dining Room, synced to `@VOICE_REFERENCE`.

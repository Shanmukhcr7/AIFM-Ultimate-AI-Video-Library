# Scene 4 Prompt (`15.00–20.00s`) — ML-008: 20-Second Fashion Founder — Atelier to Runway Showroom Tour

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 3 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@OUTFIT_REFERENCE`: Exact wardrobe lock (Tailored sand linen blazer over crisp white tee.).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (4 fashion spaces (Atelier, Cutting Table, City Street, Showroom).; camera framing comes from this prompt).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** `@PERSON_REFERENCE` centered in 65mm chest-up framing across all 4 spaces.
- **Prop Continuity:** Identical sand linen blazer and white tee across all 4 shots.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic editorial fashion documentary, ARRI Alexa 35 aesthetic. Palette: sand linen (`#D8CBB8`), warm atelier oak (`#8E6A44`), and gallery concrete (`#B8B9BC`). Camera/Optics: 65mm spherical portrait lens across all 4 locations. Hard editorial cuts at `5.00s`, `10.00s`, and `15.00s`. Lighting: Consistent soft frontal key exposure across all 4 locations (`5000K` atelier -> `4800K` table -> `3500K` golden street -> `5000K` showroom).

**ACTING TASK:**
- **DIRECTION:** Execute Scene 4 (Duration: 5 seconds. Description: Minimalist Concrete Showroom — 65mm MCU beside sleek garment rack. `END STATE`: Confident founder smile through `20.00s`.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **15.00–20.00s — SCENE 4 BEAT:** Duration: 5 seconds. Description: Minimalist Concrete Showroom — 65mm MCU beside sleek garment rack. `END STATE`: Confident founder smile through `20.00s`.
- **MOTION PROGRESSION:** - **Physics:** Sand linen blazer drapes naturally with crisp shoulder lines; fabric moves lightly during Shot 3 street walk.
- **0.00–5.00s — ATELIER:** *"Every piece starts with raw Belgian flax..."* HARD CUT.
- **5.00–10.00s — CUTTING TABLE:** *"...hand-cut for movement, never stiff..."* HARD CUT.
- **10.00–15.00s — CITY STREET:** *"...tested on real streets from morning to dusk..."* HARD CUT.
- **15.00–20.00s — SHOWROOM:** *"...before it ever reaches our rack. Collection drops Friday."* `END STATE`: Confident smile through `20.00s`.
- **END STATE:** Clean, stable composition at `20.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Identical `@PERSON_REFERENCE` face and sand linen blazer across all 4 locations.
2. Zero studio grey backdrop bleed and zero distorted background garments.

**AUDIO — RAW PRODUCTION SOUND:**
Continuous `@VOICE_REFERENCE` dialogue (`0.3–19.4s`) + subtle location room tone. No music, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (4x 5s I2V clips + `@VOICE_REFERENCE` lip-sync)

[4x 5s 65mm I2V clips anchored on `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE`, excluding studio backdrop] Shot 1: Sunlit fabric atelier beside linen bolts. Shot 2: Pattern cutting table. Shot 3: Golden-hour city street walk. Shot 4: Minimalist concrete showroom beside garment rack, ending on a warm smile. Negative prompt: outfit change, facial morphing, deformed background garments, studio grey backdrop.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (sand linen blazer); `@VOICE_REFERENCE` (cloned voice).
[0.00–5.00s — SHOT 1 ATELIER] 65mm MCU: *"Every piece starts with raw Belgian flax..."* HARD CUT.
[5.00–10.00s — SHOT 2 TABLE] 65mm MCU: *"...hand-cut for movement, never stiff..."* HARD CUT.
[10.00–15.00s — SHOT 3 STREET] 65mm walk: *"...tested on real streets from morning to dusk..."* HARD CUT.
[15.00–20.00s — SHOT 4 SHOWROOM] 65mm MCU: *"...before it ever reaches our rack. Collection drops Friday."* END STATE: Smile through 20.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across 4 sequential 5s 65mm MCU clips: Fabric Atelier -> Cutting Table -> Golden Street -> Concrete Showroom, synced to `@VOICE_REFERENCE`.

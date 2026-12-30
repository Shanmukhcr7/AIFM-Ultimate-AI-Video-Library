# Scene 2 Prompt (`3.50–7.00s`) — ML-002: 10-Second 3-Location Rapid Product Promo (Cloned Likeness + Voice)

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 1 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@OUTFIT_REFERENCE`: Exact wardrobe lock (Clean olive crew tee.).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (established set; camera framing comes from this prompt).
- `@PRODUCT_REFERENCE`: Hero product geometry, finish, and label lock (Your product (e.g., insulated bottle, pocket charger, or skincare mist).).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** `@PERSON_REFERENCE` centered in 50mm chest-up framing; `@PRODUCT_REFERENCE` held steadily in right hand with front label facing lens.
- **Prop Continuity:** Exact same `@PRODUCT_REFERENCE` and olive crew tee across all 3 locations.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic organic creator reel, natural daylight across all 3 interiors, crisp product visibility. Camera/Optics: 50mm eye-level MCU locked across all 3 locations. Hard cuts at `3.50s` and `7.00s`. Lighting: Natural window daylight (`5200K`) in Kitchen, soft side-window car daylight (`5600K`), and warm desk lamp + window (`4500K`) at Desk.

**ACTING TASK:**
- **DIRECTION:** Execute Scene 2 (Duration: 3.5 seconds. Description: Parked Car Interior — 50mm eye-level MCU in natural side-window light with `@PRODUCT_REFERENCE` visible in hand/cupholder. `END STATE`: Slight nod. HARD CUT.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **3.50–7.00s — SCENE 2 BEAT:** Duration: 3.5 seconds. Description: Parked Car Interior — 50mm eye-level MCU in natural side-window light with `@PRODUCT_REFERENCE` visible in hand/cupholder. `END STATE`: Slight nod. HARD CUT.
- **MOTION PROGRESSION:** - **Physics:** Rigid `@PRODUCT_REFERENCE` geometry with natural 5-finger grip; realistic cotton tee creases.
- **0.00–3.50s — KITCHEN:** *"I didn't think I'd use this every day..."* HARD CUT.
- **3.50–7.00s — PARKED CAR:** *"...but it literally comes from my kitchen to my commute..."* HARD CUT.
- **7.00–10.00s — STUDIO DESK:** *"...right to my desk. Link below to grab yours."* `END STATE`: Warm smile through `10.00s`.
- **END STATE:** Clean, stable composition at `7.00s` ready for a hard editorial cut / `@PREVIOUS_SCENE_LAST_FRAME` handoff to the next scene.

**PHYSICS & CONTINUITY LOCK:**
1. Identical `@PERSON_REFERENCE`, `@OUTFIT_REFERENCE`, and `@PRODUCT_REFERENCE` across all 3 locations.
2. Zero warped product label, zero extra fingers, zero studio grey backdrop bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Continuous `@VOICE_REFERENCE` dialogue (`0.2–9.7s`) + subtle location room tone. No music, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (3 short I2V clips + continuous `@VOICE_REFERENCE` lip-sync)

[3 short 50mm I2V clips anchored on `@PERSON_REFERENCE` + `@PRODUCT_REFERENCE`, excluding studio backdrop] Shot 1 (0–3.5s): Sunlit kitchen MCU holding `@PRODUCT_REFERENCE`. Shot 2 (3.5–7s): Parked car interior MCU holding `@PRODUCT_REFERENCE`. Shot 3 (7–10s): Studio desk MCU smiling beside `@PRODUCT_REFERENCE`. Negative prompt: warped product, deformed hands, outfit change, studio grey backdrop.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (olive crew tee); `@PRODUCT_REFERENCE`; `@VOICE_REFERENCE` (cloned voice).
[0.00–3.50s — SHOT 1 KITCHEN] 50mm MCU holding `@PRODUCT_REFERENCE`: *"I didn't think I'd use this every day..."* HARD CUT.
[3.50–7.00s — SHOT 2 CAR] 50mm MCU in parked car: *"...but it literally comes from my kitchen to my commute..."* HARD CUT.
[7.00–10.00s — SHOT 3 DESK] 50mm MCU at studio desk: *"...right to my desk. Link below to grab yours."* END STATE: Smile through 10.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`), `@OUTFIT_REFERENCE`, and `@PRODUCT_REFERENCE` (Omni Reference) across 3 sequential 50mm MCU clips: Kitchen (`0–3.5s`) -> Parked Car (`3.5–7s`) -> Studio Desk (`7–10s`), synced to `@VOICE_REFERENCE`.

# Scene 2 Prompt (`7.00–13.00s`) — PC-005: Weatherproof Commuter Backpack — Rainstorm & Laptop Reveal

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 1 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Rainy dusk city street + warm wooden cafe interior.; camera framing comes from this prompt).
- `@PRODUCT_REFERENCE`: Hero product geometry, finish, and label lock (Charcoal weatherproof commuter backpack. Controls silhouette, waterproof zipper seam, and subtle front mark only.).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** Shot 1: Rainy city sidewalk (`commuter centered`). Shots 2–3: Wooden cafe table (`backpack centered on table, commuter seated behind it`).
- **Prop Continuity:** Exact same charcoal `@PRODUCT_REFERENCE` backpack across all 20s; exact same silver laptop pulled from the bag in Shot 3.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic urban lifestyle commercial, ARRI Alexa 35 aesthetic. Color shifts from cool rain-slicked dusk slate (`#1D2834` / `#4A6B82`) to warm cafe oak amber (`#C98E4B` / `#3B281B`). Camera/Optics: Shot 1: 35mm gimbal follow behind/beside shoulder. Shot 2: 50mm eye-level cafe medium shot. Shot 3: 65mm close-up angled down 30° at the backpack and laptop. Hard cuts at `7.00s` and `13.00s`. Lighting: Shot 1: Cool `5600K` rainy twilight + warm storefront neon reflections. Shots 2–3: Warm `2900K` tungsten cafe pendant lighting sculpting water beads on the dry-interior bag.

**ACTING TASK:**
- **DIRECTION:** Execute Scene 2 (Duration: 6 seconds. Description: 50mm interior medium shot inside the warm cafe as `@PERSON_REFERENCE` sets the wet-beaded backpack on a wooden table and unzips the main compartment. `END STATE`: Zipper open, dry padded sleeve visible. HARD CUT.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **7.00–13.00s — SCENE 2 BEAT:** Duration: 6 seconds. Description: 50mm interior medium shot inside the warm cafe as `@PERSON_REFERENCE` sets the wet-beaded backpack on a wooden table and unzips the main compartment. `END STATE`: Zipper open, dry padded sleeve visible. HARD CUT.
- **MOTION PROGRESSION:** - **Physics:** Raindrops bead and roll off hydrophobic charcoal fabric without darkening/soaking the weave; realistic heavy zipper pull resistance; rigid aluminum laptop lifted cleanly with two hands.
- **0.00–7.00s — SHOT 1 (THE DOWNPOUR):** 35mm follow behind `@PERSON_REFERENCE` walking briskly in rain; close proximity shows water beading off `@PRODUCT_REFERENCE`. `END STATE`: Reaching warm cafe doorway. HARD CUT.
- **7.00–13.00s — SHOT 2 (THE UNZIP):** 50mm inside cafe; `@PERSON_REFERENCE` places the rain-beaded backpack on the wooden table and unzips the top seam cleanly. `END STATE`: Main compartment open, dry padded interior visible. HARD CUT.
- **13.00–20.00s — SHOT 3 (THE DRY REVEAL):** 65mm close-up as he lifts out a spotless, completely dry silver laptop and rests it beside the bag, holding hero composition through `20.00s`. `END STATE`: Dry laptop + beaded backpack centered.
- **END STATE:** Clean, stable composition at `13.00s` ready for a hard editorial cut / `@PREVIOUS_SCENE_LAST_FRAME` handoff to the next scene.

**PHYSICS & CONTINUITY LOCK:**
1. Identical `@PRODUCT_REFERENCE` backpack exterior across outdoor and indoor shots.
2. Water beads stay on the outer shell only—zero wet patches on the laptop or interior lining.
3. Natural 5-finger hand anatomy on zipper and laptop.
4. No studio grey backdrop bleed and no extra bags appearing.

**AUDIO — RAW PRODUCTION SOUND:**
Raw production foley only: steady rain pattering on waterproof nylon (`0–7s`), soft cafe door chime & quiet indoor murmur (`7–13s`), crisp zipper pull and clean laptop placement on wood (`13–20s`). No music, no narrator, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (Generate as 3 chained I2V shots using `@PREVIOUS_SCENE_LAST_FRAME`)

[Shot 1 — 7s I2V] Anchor `@PERSON_REFERENCE` in a dark navy rain jacket carrying `@PRODUCT_REFERENCE` (charcoal weatherproof backpack) on a rainy dusk city sidewalk (`@LOCATION_REFERENCE`); do not inherit studio backdrop. 35mm gimbal follow showing heavy raindrops beading and rolling off the waterproof backpack fabric as he walks briskly toward a warm cafe doorway. Negative prompt: soaked sagging fabric, deformed backpack, studio grey background, blurry neon. (Chain Shot 2 unzipping on wooden cafe table and Shot 3 lifting out a spotless dry silver laptop using `@PREVIOUS_SCENE_LAST_FRAME`.)

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & audio-visual workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE` (face/hair/build only); `@PRODUCT_REFERENCE` (charcoal weatherproof backpack); `@LOCATION_REFERENCE` (rainy dusk street & warm cafe).
[0.00–7.00s — SHOT 1] 35mm gimbal follow behind `@PERSON_REFERENCE` walking briskly in heavy rain; water beads cleanly off `@PRODUCT_REFERENCE`. END STATE: Reaching cafe door. HARD CUT.
[7.00–13.00s — SHOT 2] 50mm inside warm `2900K` cafe; `@PERSON_REFERENCE` sets the rain-beaded backpack on an oak table and unzips the top seam. END STATE: Dry interior open. HARD CUT.
[13.00–20.00s — SHOT 3] 65mm close-up lifting a spotless dry silver laptop out onto the table beside the beaded bag, held steady through 20.00s.
AUDIO (RAW FOLEY ONLY): Rain on nylon 0–7s, cafe chime 7s, crisp zipper pull & wood tap 13–20s. No music, no narrator, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@PRODUCT_REFERENCE` (Omni Reference). Shot 1 (0–7s): 35mm rainy street follow showing water beading off the charcoal backpack. Shot 2 (7–13s): 50mm warm cafe table shot unzipping the beaded backpack. Shot 3 (13–20s): 65mm close-up lifting a completely dry silver laptop onto the oak table beside the bag.

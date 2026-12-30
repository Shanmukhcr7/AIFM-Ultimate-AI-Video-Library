# Scene 1 Prompt (`0.00–10.00s`) — PC-002: Matte Ceramic Travel Mug — Instant Coffee Stain Wipe Test

**ACTIVE REFERENCES & PRIORITY:**
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Sunlit bright white Carrara marble kitchen counter.; camera framing comes from this prompt).
- `@PRODUCT_REFERENCE`: Hero product geometry, finish, and label lock (Matte-ivory ceramic travel mug with brushed steel lid. Controls silhouette, matte texture, and front emblem only.).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** Mug centered on a sunlit marble kitchen counter; shallow espresso droplets pooling neatly around the mug base on the stone; soft out-of-focus kitchen plants in the far background.
- **Prop Continuity:** Exactly one travel mug, one dry folded linen cloth, and one espresso pour from upper-left (`0–3s` only).

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic bright commercial lifestyle aesthetic, ARRI Alexa 35 clarity, natural morning highlights. Palette: matte ivory (`#F4F1EA`), dark espresso (`#23140D`), Carrara marble (`#E6E7E9`), and natural beige linen (`#CBBBA0`). Camera/Optics: 50mm spherical lens at 15-degree tabletop elevation, locked tripod with zero pan or zoom, crisp focus locked on the mug's front surface. Lighting: Bright morning window daylight (`5200K`) from camera-left casting soft natural shadows to the right, with clean soft bounce fill keeping the matte ivory bright without blown-out whites.

**SUBJECT & MOTION TASK:**
- **PRIMARY ACTION:** Execute Scene 1 (Duration: 10 seconds. Description: 50mm tabletop medium close-up (`0.00–3.50s` espresso splash across mug exterior; `3.50–7.50s` single hand with dry linen cloth wiping the mug spotless in one smooth stroke; `7.50–10.00s` clean hero hold). `END STATE`: Spotless matte-ivory mug centered on marble counter.) with realistic physical weight, inertia, and micro-detail.

**ACTION TIMING & SHOT LIST:**
- **0.00–10.00s — SCENE 1 BEAT:** Duration: 10 seconds. Description: 50mm tabletop medium close-up (`0.00–3.50s` espresso splash across mug exterior; `3.50–7.50s` single hand with dry linen cloth wiping the mug spotless in one smooth stroke; `7.50–10.00s` clean hero hold). `END STATE`: Spotless matte-ivory mug centered on marble counter.
- **MOTION PROGRESSION:** - **Physics:** Liquid beads up cleanly on the hydrophobic matte ceramic surface rather than soaking in; linen cloth compresses slightly under natural finger pressure as it wipes cleanly.
- **0.00–3.50s — THE SPILL HOOK:** Dark espresso pours from upper-left over the mug side, beading into glossy droplets on the ivory surface. `END STATE`: Mug coated in beaded espresso droplets.
- **3.50–7.50s — THE WIPE PROOF:** Hand enters smoothly from camera-right with dry beige linen cloth and wipes vertically down the mug in one effortless stroke, leaving the ivory surface 100% spotless. `END STATE`: Hand exits right, mug completely clean.
- **7.50–10.00s — THE HERO HOLD:** Spotless mug holds rock-steady in morning light through `10.00s`. `END STATE`: Clean hero packshot with upper space for product CTA text.
- **END STATE:** Clean, stable composition at `10.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Exactly one travel mug (`@PRODUCT_REFERENCE`) with consistent front emblem.
2. Natural 5-finger hand anatomy holding the cloth (no extra or fused fingers).
3. Zero lingering brown stain smudges after the wipe passes.
4. No camera drift, no CGI gloss, and no studio grey backdrop bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Raw production foley only: crisp liquid splash (`0.5–2.5s`), soft dry cloth swipe (`4.0–6.5s`), quiet morning room tone. No music, no voiceover, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (Wan 2.1 / Wan 2.2 I2V workflows)

Animate the starting keyframe of `@PRODUCT_REFERENCE` (matte-ivory travel mug on sunlit Carrara marble). Locked 50mm tabletop camera, zero pan or zoom. `0–3.5s`: Dark espresso splashes from upper-left across the matte ivory surface, beading cleanly without soaking in. `3.5–7.5s`: A single hand with a folded beige linen cloth enters from camera-right and wipes the mug spotless in one smooth vertical stroke before exiting. `7.5–10s`: Spotless mug holds steady in bright morning window light. Negative prompt: deformed fingers, lingering coffee stains, warped mug silhouette, camera shake, studio grey background.

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ & audio-visual workflows)

ACTIVE REFERENCES: `@PRODUCT_REFERENCE` (matte-ivory travel mug); `@LOCATION_REFERENCE` (sunlit Carrara marble counter).
[0.00–10.00s — LOCKED 50mm COMMERCIAL DEMO] [0.00–3.50s] Dark espresso splashes over `@PRODUCT_REFERENCE`, beading on the hydrophobic matte surface. [3.50–7.50s] A hand enters from right with a dry beige linen cloth and wipes the mug spotless in one clean pass, then exits. [7.50–10.00s] Spotless mug holds rock-steady in morning light.
AUDIO (RAW FOLEY ONLY): Espresso splash, crisp linen wipe, quiet morning kitchen ambience. No music, no narrator, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling 1.6 / 2.x I2V & Omni Reference workflows)

Anchor `@PRODUCT_REFERENCE` via Omni Reference on a sunlit marble counter with a locked 50mm camera. `0–3.5s`: Espresso splashes across the mug exterior and beads naturally. `3.5–7.5s`: One hand with a dry linen cloth wipes the surface completely spotless in a single downward pass and exits frame-right. `7.5–10s`: Hold cleanly on the spotless hero mug. Preserve rigid mug geometry and natural 5-finger hand anatomy.

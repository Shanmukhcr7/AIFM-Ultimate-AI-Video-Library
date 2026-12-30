# Scene 4 Prompt (`15.00–20.00s`) — TT-001: Jaipur Pink Archway to Kyoto Bamboo Match-Cut Journey

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 3 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@OUTFIT_REFERENCE`: Exact wardrobe lock (Sand-colored linen overshirt, dark olive trousers, and tan canvas daypack. Controls wardrobe and backpack silhouette across all 4 locations.).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Optional location anchors for Jaipur courtyard, Kyoto bamboo path, coastal arch, and lantern alley.; camera framing comes from this prompt).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** Traveler always centered horizontally in the middle third of the 9:16 frame, walking away from camera along a straight central axis; architectural archways/corridors frame him symmetrically left and right.
- **Prop Continuity:** Exact same sand linen overshirt, dark olive trousers, and tan canvas backpack on every frame. No backpack straps disappearing, no luggage swaps.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic vertical travel cinema, ARRI Alexa 35 aesthetic, 24fps with 180-degree shutter motion blur and subtle organic grain. Color grade transitions cleanly per location: Jaipur warm terracotta-gold (`#D98A6C` / `#E8B878`), Kyoto cool jade-emerald (`#3E6B52` / `#A7C4B5`), Coastal crisp azure (`#2B7A9B`), and Night Alley glowing amber tungsten (`#E09038` / `#1A1D24`). Camera/Optics: 35mm wide-angle rectilinear spherical lens in vertical 9:16 framing, eye-level gimbal tracking shot following 1.5 meters behind `@PERSON_REFERENCE`. Hard editorial cuts at `5.00s`, `10.00s`, and `15.00s` on peak forward velocity; zero focal-length jumps, zero digital zoom, zero artificial whip-blur overlays. Lighting: Shot 1: Warm golden-hour sun from camera-left casting long diagonal sandstone shadows. Shot 2: Soft diffused cool morning light filtering through tall bamboo canopy. Shot 3: Crisp coastal daylight with bright sea bounce. Shot 4: Warm `2700K` practical paper-lantern glow reflecting off damp cobblestones.

**ACTING TASK:**
- **DIRECTION:** Execute Scene 4 (Duration: 5 seconds. Description: Night Lantern Alley — Hard match-cut gliding past warm amber lanterns over glistening wet cobblestones; `@PERSON_REFERENCE` pauses and turns 3/4 back toward camera. `END STATE`: Calm eye-level portrait hold with clean upper-frame space for destination title.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **15.00–20.00s — SCENE 4 BEAT:** Duration: 5 seconds. Description: Night Lantern Alley — Hard match-cut gliding past warm amber lanterns over glistening wet cobblestones; `@PERSON_REFERENCE` pauses and turns 3/4 back toward camera. `END STATE`: Calm eye-level portrait hold with clean upper-frame space for destination title.
- **MOTION PROGRESSION:** - **Physics:** Natural human walking gait with realistic shoulder sway, heel-to-toe weight transfer, linen shirt folds creasing across the back under the backpack straps, and gentle hair movement in breeze.
- **0.00–5.00s — SHOT 1 (JAIPUR ARCH):** Gimbal tracks behind `@PERSON_REFERENCE` walking briskly toward a symmetrical carved pink sandstone archway; camera accelerates slightly in the last `1.0s` into the arch center. `END STATE`: Archway walls filling left/right edges, traveler centered. HARD CUT.
- **5.00–10.00s — SHOT 2 (KYOTO BAMBOO):** Emerging at identical centered scale into a misty green bamboo stone path in cool morning light, matching walking stride seamlessly. `END STATE`: Traveler centered between tall bamboo stalks. HARD CUT.
- **10.00–15.00s — SHOT 3 (COASTAL ARCH):** Exiting a weathered stone arch overlooking turquoise waves; traveler slows slightly at the coastal terrace. `END STATE`: Traveler centered against bright sea horizon. HARD CUT.
- **15.00–20.00s — SHOT 4 (LANTERN ALLEY):** Gliding into a warm amber lantern-lit alley over wet cobblestones; at `17.0s` traveler pauses, turns 3/4 back toward camera with a calm, genuine smile, and holds through `20.00s`. `END STATE`: Clean 3/4 portrait with headroom for title overlay.
- **END STATE:** Clean, stable composition at `20.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Exactly one traveler (`@PERSON_REFERENCE`) in identical `@OUTFIT_REFERENCE` and tan canvas backpack across all 20 seconds.
2. Symmetrical centered framing in the middle third maintained across all 4 shots so match cuts align cleanly.
3. Zero focal-length shifts, zero outfit color changes, and zero distorted background pedestrians.
4. No studio grey backdrop bleed and no CGI morphing between cuts.

**AUDIO — RAW PRODUCTION SOUND:**
Raw environmental sound design: rhythmic footsteps morphing seamlessly from dry sandstone (`0–5s`) to damp gravel (`5–10s`) to stone terrace (`10–15s`) to wet cobblestones (`15–20s`), subtle bamboo wind rustle, distant coastal surf, and soft evening alley murmur. No narrator, no subtitles.

---

## Model-Specific Scene Adaptations

### Happy Wan
> **Compatibility:** Optimised but untested (Generate as 4 separate 5s I2V clips using centered keyframes and join via hard cuts)

[Generate per 5s clip with `@OUTFIT_REFERENCE` locked] Shot 1 (0–5s): Eye-level 35mm vertical 9:16 gimbal tracking shot 1.5m behind `@PERSON_REFERENCE` wearing a sand linen overshirt, olive trousers, and tan canvas backpack, walking briskly along a straight center axis toward a symmetrical carved pink sandstone archway in Jaipur at golden hour. Warm diagonal sunlight, natural linen creasing under backpack straps, camera accelerating smoothly into the centered arch threshold. Negative prompt: outfit color change, backpack disappearing, off-center framing, jerky camera shake, distorted pedestrians. (Repeat per location keyframe keeping identical 35mm scale and centered middle-third position; in Shot 4, add natural 3/4 turn and calm smile at 2.5s.)

### Seedance
> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot continuity workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE` (face/hair/build for Shot 4 turn; do not inherit studio backdrop); `@OUTFIT_REFERENCE` (sand linen overshirt, olive trousers, tan canvas backpack locked in all shots).
[0.00–5.00s — SHOT 1] Vertical 9:16, 35mm eye-level gimbal follow 1.5m behind `@PERSON_REFERENCE` walking straight into a symmetrical Jaipur pink sandstone archway in warm golden light. END STATE: Traveler centered in arch threshold. HARD CUT.
[5.00–10.00s — SHOT 2] Identical centered scale emerging into a misty emerald Kyoto bamboo stone path in cool morning light, matching stride. END STATE: Traveler centered between bamboo stalks. HARD CUT.
[10.00–15.00s — SHOT 3] Exiting a coastal stone arch overlooking turquoise waves. END STATE: Traveler centered against sea horizon. HARD CUT.
[15.00–20.00s — SHOT 4] Gliding into a warm amber lantern alley over wet cobblestones; at 17.0s `@PERSON_REFERENCE` pauses, turns 3/4 back with a natural blink and calm smile, holding through 20.00s.
AUDIO: Footsteps morphing from sandstone to gravel to wet stone with subtle wind and surf. No narrator, no subtitles.

### Kling
> **Compatibility:** Optimised but untested (Kling Start/End Frame & Omni Reference workflows)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` (sand linen overshirt + tan canvas backpack) via Omni Reference. Generate 4 sequential 5s vertical 9:16 clips with identical 35mm eye-level gimbal follow centered in the middle third: Shot 1 approaches a symmetrical Jaipur terracotta archway; Shot 2 exits into a misty Kyoto bamboo corridor; Shot 3 exits a coastal stone arch; Shot 4 enters a warm lantern alley where the traveler pauses and turns 3/4 toward camera with a relaxed smile. Keep backpack, linen folds, and walking cadence consistent across every cut.

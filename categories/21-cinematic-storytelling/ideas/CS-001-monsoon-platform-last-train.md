# CS-001: Monsoon Platform — The Last Train Reunion

Category: 21. Cinematic Storytelling
Subcategory: Atmospheric Drama & Character Vignette
Concept ID: CS-001
Target Audience: AI filmmakers, film students, indie directors, and narrative storytellers
Recommended Platform: YouTube / Vimeo / Short Film Festivals
Duration: 30 seconds
Difficulty: Intermediate
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a rain-lashed Indian railway platform at dusk, a young woman (`@PERSON_REFERENCE`) waits alone under a flickering yellow station lamp clutching a weathered brass tiffin box. As an express train thunders past and clears, the opposite platform reveals a familiar figure, melting her quiet anxiety into relief.

## Creative Objective

Demonstrate how restrained acting, atmospheric weather, and visual reveal timing can tell a complete emotional story in 30 seconds without dialogue exposition.

## Why This Concept Works

Classic cinema tension relies on *anticipation + obstruction + reveal*. Using a passing train as a dedicated cutaway wipe creates authentic dramatic suspense without artificial VFX while protecting character facial identity from foreground occlusion.

## Visual Hook

In the opening 3 seconds (`0.00–3.00s`), heavy monsoon rain streaks through a warm tungsten station bulb while `@PERSON_REFERENCE` stands motionless in a deep teal cotton saree, eyes scanning the empty glistening tracks.

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` — 3-panel 16:9 character sheet of the woman (front face erased, back, right-half portrait). Controls facial identity, hair, build, and skin texture only.
  - `@OUTFIT_REFERENCE` — Deep teal handloom cotton saree with subtle gold border and damp dark wool shawl. Controls wardrobe texture and drape only.
  - `@LOCATION_REFERENCE` — Heritage Indian railway station platform at twilight in monsoon rain. Controls tin roof, concrete tiles, cast-iron pillars, lighting, and palette only.
  - `@PREVIOUS_SCENE_LAST_FRAME` — Extracted last frame when chaining Shots 1–4 in Happy Wan or Kling.
  - **Do Not Inherit:** Do not inherit grey studio backdrops, panel borders, or static sheet poses from `@PERSON_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 16:9 (2.39:1 letterbox optional in post), natural 24fps filmic motion blur
- 4 chained shots (`8s + 7s + 8s + 7s = 30s`) with hard editorial cuts
- Raw production sound only (steady monsoon rain on tin roof, distant train horn, passing rail clatter, quiet breath)

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — 3-panel 16:9 character sheet of the woman (front face erased, back, right-half portrait). Controls facial identity, hair, build, and skin texture only.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Heritage Indian railway station platform at twilight in monsoon rain. Controls tin roof, concrete tiles, cast-iron pillars, lighting, and palette only.)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Deep teal handloom cotton saree with subtle gold border and damp dark wool shawl. Controls wardrobe texture and drape only.)
- **Total Scenes Required:** 4 scene(s) (Scene 1: 0.00–8.00s, Scene 2: 8.00–15.00s, Scene 3: 15.00–23.00s, Scene 4: 23.00–30.00s)

## Character Sheet Prompt

> **Purpose:** Generate a clean 3-panel 16:9 `@PERSON_REFERENCE` character sheet first so facial identity, build, hair, and `@OUTFIT_REFERENCE` stay 100% locked across every scene.

ONE WIDE 16:9 CHARACTER SHEET containing THREE panels of the exact same person (3-panel 16:9 character sheet of the woman (front face erased, back, right-half portrait). Controls facial identity, hair, build, and skin texture only.), arranged across ONE continuous seamless mid-grey studio backdrop (`#8D8F91` backdrop blending smoothly into `#7A7C7E` floor) with NO panel borders, NO dividing lines, NO frames, and NO studio equipment (no softboxes, stands, lamps, or cables) anywhere in the image:
- **LEFT HALF (TWO FULL-LENGTH FIGURES SIDE BY SIDE, SAME HEIGHT & GROUND LINE):**
  1. **FRONT FULL-BODY VIEW:** Standing squarely facing camera, weight even on both feet hip-width apart, arms relaxed at sides, hands open and empty. **ERASE THE FACE** on this front full-body figure and leave a smooth, blank, softly blurred oval in neutral muted skin tone with NO eyes, nose, or mouth—so the right-half portrait is the sole facial identity reference.
  2. **BACK FULL-BODY VIEW:** Turned 180 degrees away from camera at identical scale, showing the back of the hairstyle, collar, shoulders, and full garment continuity.
- **RIGHT HALF (ONE LARGE TIGHT HEAD-AND-SHOULDERS PORTRAIT):**
  3. **PORTRAIT CLOSE-UP:** Cropped from just above the crown down to mid-chest, filling the full height of the right half. Preserve exact facial proportions, natural skin pores, eye shape, jawline, and hairstyle from `3-panel 16:9 character sheet of the woman (front face erased, back, right-half portrait). Controls facial identity, hair, build, and skin texture only.`. Neutral, composed expression with relaxed lips and direct eye contact into the lens.
- **WARDROBE (`@OUTFIT_REFERENCE`):** Deep teal handloom cotton saree with subtle gold border and damp dark wool shawl. Controls wardrobe texture and drape only.. Realistic textile weave, natural seams, clean fit, zero extra logos or clutter. Hands empty.
- **LIGHTING, OPTICS & COLOR:** Soft, even 360-degree tent lighting with neutral white balance, gentle shadow falloff (`#5E6660` shadow tint, `#E8D9C3` highlight warmth), 50mm lens at f/5.6 for the full-body panels from hip height, short telephoto portrait lens at eye level for the portrait panel. Photorealistic indie cinema photographed on ARRI Alexa 35 aesthetic with subtle 35mm film grain and 180-degree shutter motion blur. Palette: warm tungsten amber (`#E6A24C`), deep teal handloom cotton (`#1B4D54`), cool monsoon twilight slate (`#2A3B4C`), and wet concrete reflections (`#161D24`).

## Location Sheet Prompt

> **Purpose:** Generate an empty, clean `@LOCATION_REFERENCE` set still captured moments before talent enters, locking architecture, materials, stationary props, and light.

A straight-on, eye-level wide architectural still in 16:9 of the empty set: Heritage Indian railway station platform at twilight in monsoon rain. Controls tin roof, concrete tiles, cast-iron pillars, lighting, and palette only.. **SPATIAL LAYOUT & SURFACES:** - **Physical Geography:** `@PERSON_REFERENCE` stands on the near platform (`LEFT-CENTRE`), facing slightly toward screen-right/tracks; cast-iron station pillar behind her left shoulder; corrugated tin roof overhead; wet concrete platform edge and twin steel tracks running diagonally across midground; opposite platform dimly lit in the far misty background.
- **Prop Continuity:** Exactly one woman, one brass tiffin box held in both hands (never set down or duplicated), and one passing train in Shot 2 only. No extra commuters crowding her frame. Every prop rests completely stationary in its assigned position; zero people, zero moving pets, zero stray cables, and zero readable accidental text or watermarks. **OPTICS & PERSPECTIVE:** Shot on a 28mm–35mm full-frame-equivalent rectilinear lens with straight verticals, natural perspective, and deep clarity across foreground and background (no anamorphic stretch or lens flare streaks). **LIGHTING & PALETTE:** Warm overhead `2700K` tungsten practical bulb casting a soft golden pool over `@PERSON_REFERENCE`, cool steel-blue monsoon twilight (`5800K`) filling the background rain mist, and crisp silver rim light catching rain droplets on her damp shawl and stray hair strands. **LOOK & GRADE:** Photorealistic indie cinema photographed on ARRI Alexa 35 aesthetic with subtle 35mm film grain and 180-degree shutter motion blur. Palette: warm tungsten amber (`#E6A24C`), deep teal handloom cotton (`#1B4D54`), cool monsoon twilight slate (`#2A3B4C`), and wet concrete reflections (`#161D24`). HEX PALETTE ANCHORS: `["#EFE9DD", "#C9A97A", "#6B5F55", "#2E2A28"]`.

## Scene Breakdown

Scene 1 (`0.00–8.00s`):
Duration: 8 seconds.
Description: Eye-level 65mm medium close-up of `@PERSON_REFERENCE` under the tin roof, clutching a weathered brass tiffin box; warm bulb flickers gently as rain pours behind her. `END STATE`: Her eyes shift sharply toward approaching headlights offscreen-left. HARD CUT.

Scene 2 (`8.00–15.00s`):
Duration: 7 seconds.
Description: 35mm wide-to-medium cutaway of tracks as bright headlights pierce the downpour and a blue-and-silver express train rushes diagonally across frame. `END STATE`: Final carriage clearing the right edge of frame. HARD CUT.

Scene 3 (`15.00–23.00s`):
Duration: 8 seconds.
Description: 75mm medium close-up on `@PERSON_REFERENCE` as wind settles; slow, deliberate dolly-in as her tense shoulders drop in quiet recognition. `END STATE`: Eyes widening softly, grip loosening slightly on the tiffin handle. HARD CUT.

Scene 4 (`23.00–30.00s`):
Duration: 7 seconds.
Description: Brief reverse over-the-shoulder glimpse across wet tracks (`23.00–25.50s`), hard cut back to tight 85mm close-up (`25.50–30.00s`) of her warm, relieved, tear-bright smile in warm tungsten glow. `END STATE`: Calm smile held through `30.00s`.

## Scene-by-Scene Production Prompts

### Scene 1 Prompt (`0.00–8.00s`)

**ACTIVE REFERENCES & PRIORITY:**
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@OUTFIT_REFERENCE`: Exact wardrobe lock (Deep teal handloom cotton saree with subtle gold border and damp dark wool shawl. Controls wardrobe texture and drape only.).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Heritage Indian railway station platform at twilight in monsoon rain. Controls tin roof, concrete tiles, cast-iron pillars, lighting, and palette only.; camera framing comes from this prompt).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** `@PERSON_REFERENCE` stands on the near platform (`LEFT-CENTRE`), facing slightly toward screen-right/tracks; cast-iron station pillar behind her left shoulder; corrugated tin roof overhead; wet concrete platform edge and twin steel tracks running diagonally across midground; opposite platform dimly lit in the far misty background.
- **Prop Continuity:** Exactly one woman, one brass tiffin box held in both hands (never set down or duplicated), and one passing train in Shot 2 only. No extra commuters crowding her frame.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic indie cinema photographed on ARRI Alexa 35 aesthetic with subtle 35mm film grain and 180-degree shutter motion blur. Palette: warm tungsten amber (`#E6A24C`), deep teal handloom cotton (`#1B4D54`), cool monsoon twilight slate (`#2A3B4C`), and wet concrete reflections (`#161D24`). Camera/Optics: 65mm–85mm spherical portrait lenses at comfortable eye-level distance for Shots 1, 3, and 4 (keeping complete head, hair, ears, jawline, chin, and shoulders naturally framed); 35mm wide lens for the Shot 2 train cutaway. Slow deliberate dolly-in in Shot 3; hard editorial cuts between shots. Zero digital zoom, zero artificial transitions. Lighting: Warm overhead `2700K` tungsten practical bulb casting a soft golden pool over `@PERSON_REFERENCE`, cool steel-blue monsoon twilight (`5800K`) filling the background rain mist, and crisp silver rim light catching rain droplets on her damp shawl and stray hair strands.

**ACTING TASK:**
- **DIRECTION:** Execute Scene 1 (Duration: 8 seconds. Description: Eye-level 65mm medium close-up of `@PERSON_REFERENCE` under the tin roof, clutching a weathered brass tiffin box; warm bulb flickers gently as rain pours behind her. `END STATE`: Her eyes shift sharply toward approaching headlights offscreen-left. HARD CUT.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **0.00–8.00s — SCENE 1 BEAT:** Duration: 8 seconds. Description: Eye-level 65mm medium close-up of `@PERSON_REFERENCE` under the tin roof, clutching a weathered brass tiffin box; warm bulb flickers gently as rain pours behind her. `END STATE`: Her eyes shift sharply toward approaching headlights offscreen-left. HARD CUT.
- **MOTION PROGRESSION:** - **Physics:** Heavy monsoon rain streaks with realistic wind angle; wet cotton saree and wool shawl cling naturally with damp weight; loose hair strands stir realistically in the train's wind wake; fingers press naturally against the cool brass tiffin handle with real skin compression.
- **0.00–8.00s — SHOT 1 (THE WAIT):** 65mm MCU under the tin roof. Heavy rain falls behind her; at `4.5s` her eyes shift slightly toward offscreen-left as a distant headlight glow reflects on wet rails. `END STATE`: Alert, hopeful gaze locked toward the approaching train. HARD CUT.
- **8.00–15.00s — SHOT 2 (THE TRAIN WIPE):** 35mm cutaway of wet tracks as bright headlights pierce rain mist and a blue-and-silver express train thunders diagonally across frame (`9.5–14.5s`). `END STATE`: Last carriage clearing frame-right, mist swirling. HARD CUT.
- **15.00–23.00s — SHOT 3 (THE RECOGNITION):** 75mm MCU on `@PERSON_REFERENCE` as stray hair settles from the passing wind. Camera dollies slowly inward (`16.0–22.0s`); her tense shoulders drop gently and her eyes widen slightly in quiet recognition. `END STATE`: Softened posture, hands relaxing slightly on the tiffin box. HARD CUT.
- **23.00–30.00s — SHOT 4 (THE REUNION):** `23.00–25.50s` brief over-the-shoulder view across wet tracks of a blurred silhouette with an umbrella on the opposite platform; HARD CUT at `25.50s` to 85mm close-up of `@PERSON_REFERENCE` breaking into a quiet, tear-bright closed-mouth smile, held steady through `30.00s`. `END STATE`: Warm smiling close-up with rain glistening in rim light.
- **END STATE:** Clean, stable composition at `8.00s` ready for a hard editorial cut / `@PREVIOUS_SCENE_LAST_FRAME` handoff to the next scene.

**PHYSICS & CONTINUITY LOCK:**
1. Identical facial identity (`@PERSON_REFERENCE`), deep teal saree, and damp shawl (`@OUTFIT_REFERENCE`) across Shots 1, 3, and 4.
2. Exactly one brass tiffin box held continuously by `@PERSON_REFERENCE`.
3. Never let the train pass directly in front of her face in the same shot (use Shot 2 cutaway to prevent occlusion morphing).
4. Zero dry-looking clothing in rain, zero exaggerated cartoon crying, zero flickering pillars, and zero studio grey backdrop bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Raw production sound only: steady monsoon rain pattering on corrugated tin roof (`0–30s`), distant low train horn at `3.8s`, loud rhythmic steel-on-rail clatter peaking `9.5–14.5s` and fading cleanly, quiet relieved exhale at `26.0s`. No music, no narrator, no dialogue, no subtitles.

### Scene 2 Prompt (`8.00–15.00s`)

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 1 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@OUTFIT_REFERENCE`: Exact wardrobe lock (Deep teal handloom cotton saree with subtle gold border and damp dark wool shawl. Controls wardrobe texture and drape only.).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Heritage Indian railway station platform at twilight in monsoon rain. Controls tin roof, concrete tiles, cast-iron pillars, lighting, and palette only.; camera framing comes from this prompt).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** `@PERSON_REFERENCE` stands on the near platform (`LEFT-CENTRE`), facing slightly toward screen-right/tracks; cast-iron station pillar behind her left shoulder; corrugated tin roof overhead; wet concrete platform edge and twin steel tracks running diagonally across midground; opposite platform dimly lit in the far misty background.
- **Prop Continuity:** Exactly one woman, one brass tiffin box held in both hands (never set down or duplicated), and one passing train in Shot 2 only. No extra commuters crowding her frame.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic indie cinema photographed on ARRI Alexa 35 aesthetic with subtle 35mm film grain and 180-degree shutter motion blur. Palette: warm tungsten amber (`#E6A24C`), deep teal handloom cotton (`#1B4D54`), cool monsoon twilight slate (`#2A3B4C`), and wet concrete reflections (`#161D24`). Camera/Optics: 65mm–85mm spherical portrait lenses at comfortable eye-level distance for Shots 1, 3, and 4 (keeping complete head, hair, ears, jawline, chin, and shoulders naturally framed); 35mm wide lens for the Shot 2 train cutaway. Slow deliberate dolly-in in Shot 3; hard editorial cuts between shots. Zero digital zoom, zero artificial transitions. Lighting: Warm overhead `2700K` tungsten practical bulb casting a soft golden pool over `@PERSON_REFERENCE`, cool steel-blue monsoon twilight (`5800K`) filling the background rain mist, and crisp silver rim light catching rain droplets on her damp shawl and stray hair strands.

**ACTING TASK:**
- **DIRECTION:** Execute Scene 2 (Duration: 7 seconds. Description: 35mm wide-to-medium cutaway of tracks as bright headlights pierce the downpour and a blue-and-silver express train rushes diagonally across frame. `END STATE`: Final carriage clearing the right edge of frame. HARD CUT.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **8.00–15.00s — SCENE 2 BEAT:** Duration: 7 seconds. Description: 35mm wide-to-medium cutaway of tracks as bright headlights pierce the downpour and a blue-and-silver express train rushes diagonally across frame. `END STATE`: Final carriage clearing the right edge of frame. HARD CUT.
- **MOTION PROGRESSION:** - **Physics:** Heavy monsoon rain streaks with realistic wind angle; wet cotton saree and wool shawl cling naturally with damp weight; loose hair strands stir realistically in the train's wind wake; fingers press naturally against the cool brass tiffin handle with real skin compression.
- **0.00–8.00s — SHOT 1 (THE WAIT):** 65mm MCU under the tin roof. Heavy rain falls behind her; at `4.5s` her eyes shift slightly toward offscreen-left as a distant headlight glow reflects on wet rails. `END STATE`: Alert, hopeful gaze locked toward the approaching train. HARD CUT.
- **8.00–15.00s — SHOT 2 (THE TRAIN WIPE):** 35mm cutaway of wet tracks as bright headlights pierce rain mist and a blue-and-silver express train thunders diagonally across frame (`9.5–14.5s`). `END STATE`: Last carriage clearing frame-right, mist swirling. HARD CUT.
- **15.00–23.00s — SHOT 3 (THE RECOGNITION):** 75mm MCU on `@PERSON_REFERENCE` as stray hair settles from the passing wind. Camera dollies slowly inward (`16.0–22.0s`); her tense shoulders drop gently and her eyes widen slightly in quiet recognition. `END STATE`: Softened posture, hands relaxing slightly on the tiffin box. HARD CUT.
- **23.00–30.00s — SHOT 4 (THE REUNION):** `23.00–25.50s` brief over-the-shoulder view across wet tracks of a blurred silhouette with an umbrella on the opposite platform; HARD CUT at `25.50s` to 85mm close-up of `@PERSON_REFERENCE` breaking into a quiet, tear-bright closed-mouth smile, held steady through `30.00s`. `END STATE`: Warm smiling close-up with rain glistening in rim light.
- **END STATE:** Clean, stable composition at `15.00s` ready for a hard editorial cut / `@PREVIOUS_SCENE_LAST_FRAME` handoff to the next scene.

**PHYSICS & CONTINUITY LOCK:**
1. Identical facial identity (`@PERSON_REFERENCE`), deep teal saree, and damp shawl (`@OUTFIT_REFERENCE`) across Shots 1, 3, and 4.
2. Exactly one brass tiffin box held continuously by `@PERSON_REFERENCE`.
3. Never let the train pass directly in front of her face in the same shot (use Shot 2 cutaway to prevent occlusion morphing).
4. Zero dry-looking clothing in rain, zero exaggerated cartoon crying, zero flickering pillars, and zero studio grey backdrop bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Raw production sound only: steady monsoon rain pattering on corrugated tin roof (`0–30s`), distant low train horn at `3.8s`, loud rhythmic steel-on-rail clatter peaking `9.5–14.5s` and fading cleanly, quiet relieved exhale at `26.0s`. No music, no narrator, no dialogue, no subtitles.

### Scene 3 Prompt (`15.00–23.00s`)

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@OUTFIT_REFERENCE`: Exact wardrobe lock (Deep teal handloom cotton saree with subtle gold border and damp dark wool shawl. Controls wardrobe texture and drape only.).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Heritage Indian railway station platform at twilight in monsoon rain. Controls tin roof, concrete tiles, cast-iron pillars, lighting, and palette only.; camera framing comes from this prompt).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** `@PERSON_REFERENCE` stands on the near platform (`LEFT-CENTRE`), facing slightly toward screen-right/tracks; cast-iron station pillar behind her left shoulder; corrugated tin roof overhead; wet concrete platform edge and twin steel tracks running diagonally across midground; opposite platform dimly lit in the far misty background.
- **Prop Continuity:** Exactly one woman, one brass tiffin box held in both hands (never set down or duplicated), and one passing train in Shot 2 only. No extra commuters crowding her frame.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic indie cinema photographed on ARRI Alexa 35 aesthetic with subtle 35mm film grain and 180-degree shutter motion blur. Palette: warm tungsten amber (`#E6A24C`), deep teal handloom cotton (`#1B4D54`), cool monsoon twilight slate (`#2A3B4C`), and wet concrete reflections (`#161D24`). Camera/Optics: 65mm–85mm spherical portrait lenses at comfortable eye-level distance for Shots 1, 3, and 4 (keeping complete head, hair, ears, jawline, chin, and shoulders naturally framed); 35mm wide lens for the Shot 2 train cutaway. Slow deliberate dolly-in in Shot 3; hard editorial cuts between shots. Zero digital zoom, zero artificial transitions. Lighting: Warm overhead `2700K` tungsten practical bulb casting a soft golden pool over `@PERSON_REFERENCE`, cool steel-blue monsoon twilight (`5800K`) filling the background rain mist, and crisp silver rim light catching rain droplets on her damp shawl and stray hair strands.

**ACTING TASK:**
- **DIRECTION:** Execute Scene 3 (Duration: 8 seconds. Description: 75mm medium close-up on `@PERSON_REFERENCE` as wind settles; slow, deliberate dolly-in as her tense shoulders drop in quiet recognition. `END STATE`: Eyes widening softly, grip loosening slightly on the tiffin handle. HARD CUT.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **15.00–23.00s — SCENE 3 BEAT:** Duration: 8 seconds. Description: 75mm medium close-up on `@PERSON_REFERENCE` as wind settles; slow, deliberate dolly-in as her tense shoulders drop in quiet recognition. `END STATE`: Eyes widening softly, grip loosening slightly on the tiffin handle. HARD CUT.
- **MOTION PROGRESSION:** - **Physics:** Heavy monsoon rain streaks with realistic wind angle; wet cotton saree and wool shawl cling naturally with damp weight; loose hair strands stir realistically in the train's wind wake; fingers press naturally against the cool brass tiffin handle with real skin compression.
- **0.00–8.00s — SHOT 1 (THE WAIT):** 65mm MCU under the tin roof. Heavy rain falls behind her; at `4.5s` her eyes shift slightly toward offscreen-left as a distant headlight glow reflects on wet rails. `END STATE`: Alert, hopeful gaze locked toward the approaching train. HARD CUT.
- **8.00–15.00s — SHOT 2 (THE TRAIN WIPE):** 35mm cutaway of wet tracks as bright headlights pierce rain mist and a blue-and-silver express train thunders diagonally across frame (`9.5–14.5s`). `END STATE`: Last carriage clearing frame-right, mist swirling. HARD CUT.
- **15.00–23.00s — SHOT 3 (THE RECOGNITION):** 75mm MCU on `@PERSON_REFERENCE` as stray hair settles from the passing wind. Camera dollies slowly inward (`16.0–22.0s`); her tense shoulders drop gently and her eyes widen slightly in quiet recognition. `END STATE`: Softened posture, hands relaxing slightly on the tiffin box. HARD CUT.
- **23.00–30.00s — SHOT 4 (THE REUNION):** `23.00–25.50s` brief over-the-shoulder view across wet tracks of a blurred silhouette with an umbrella on the opposite platform; HARD CUT at `25.50s` to 85mm close-up of `@PERSON_REFERENCE` breaking into a quiet, tear-bright closed-mouth smile, held steady through `30.00s`. `END STATE`: Warm smiling close-up with rain glistening in rim light.
- **END STATE:** Clean, stable composition at `23.00s` ready for a hard editorial cut / `@PREVIOUS_SCENE_LAST_FRAME` handoff to the next scene.

**PHYSICS & CONTINUITY LOCK:**
1. Identical facial identity (`@PERSON_REFERENCE`), deep teal saree, and damp shawl (`@OUTFIT_REFERENCE`) across Shots 1, 3, and 4.
2. Exactly one brass tiffin box held continuously by `@PERSON_REFERENCE`.
3. Never let the train pass directly in front of her face in the same shot (use Shot 2 cutaway to prevent occlusion morphing).
4. Zero dry-looking clothing in rain, zero exaggerated cartoon crying, zero flickering pillars, and zero studio grey backdrop bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Raw production sound only: steady monsoon rain pattering on corrugated tin roof (`0–30s`), distant low train horn at `3.8s`, loud rhythmic steel-on-rail clatter peaking `9.5–14.5s` and fading cleanly, quiet relieved exhale at `26.0s`. No music, no narrator, no dialogue, no subtitles.

### Scene 4 Prompt (`23.00–30.00s`)

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 3 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop).
- `@OUTFIT_REFERENCE`: Exact wardrobe lock (Deep teal handloom cotton saree with subtle gold border and damp dark wool shawl. Controls wardrobe texture and drape only.).
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Heritage Indian railway station platform at twilight in monsoon rain. Controls tin roof, concrete tiles, cast-iron pillars, lighting, and palette only.; camera framing comes from this prompt).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** `@PERSON_REFERENCE` stands on the near platform (`LEFT-CENTRE`), facing slightly toward screen-right/tracks; cast-iron station pillar behind her left shoulder; corrugated tin roof overhead; wet concrete platform edge and twin steel tracks running diagonally across midground; opposite platform dimly lit in the far misty background.
- **Prop Continuity:** Exactly one woman, one brass tiffin box held in both hands (never set down or duplicated), and one passing train in Shot 2 only. No extra commuters crowding her frame.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic indie cinema photographed on ARRI Alexa 35 aesthetic with subtle 35mm film grain and 180-degree shutter motion blur. Palette: warm tungsten amber (`#E6A24C`), deep teal handloom cotton (`#1B4D54`), cool monsoon twilight slate (`#2A3B4C`), and wet concrete reflections (`#161D24`). Camera/Optics: 65mm–85mm spherical portrait lenses at comfortable eye-level distance for Shots 1, 3, and 4 (keeping complete head, hair, ears, jawline, chin, and shoulders naturally framed); 35mm wide lens for the Shot 2 train cutaway. Slow deliberate dolly-in in Shot 3; hard editorial cuts between shots. Zero digital zoom, zero artificial transitions. Lighting: Warm overhead `2700K` tungsten practical bulb casting a soft golden pool over `@PERSON_REFERENCE`, cool steel-blue monsoon twilight (`5800K`) filling the background rain mist, and crisp silver rim light catching rain droplets on her damp shawl and stray hair strands.

**ACTING TASK:**
- **DIRECTION:** Execute Scene 4 (Duration: 7 seconds. Description: Brief reverse over-the-shoulder glimpse across wet tracks (`23.00–25.50s`), hard cut back to tight 85mm close-up (`25.50–30.00s`) of her warm, relieved, tear-bright smile in warm tungsten glow. `END STATE`: Calm smile held through `30.00s`.) naturally with zero awareness of a camera crew.
- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.
- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.
- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.
- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. (Safety: gaze always engaged—never a frozen, glassy stare.)

**ACTION TIMING & SHOT LIST:**
- **23.00–30.00s — SCENE 4 BEAT:** Duration: 7 seconds. Description: Brief reverse over-the-shoulder glimpse across wet tracks (`23.00–25.50s`), hard cut back to tight 85mm close-up (`25.50–30.00s`) of her warm, relieved, tear-bright smile in warm tungsten glow. `END STATE`: Calm smile held through `30.00s`.
- **MOTION PROGRESSION:** - **Physics:** Heavy monsoon rain streaks with realistic wind angle; wet cotton saree and wool shawl cling naturally with damp weight; loose hair strands stir realistically in the train's wind wake; fingers press naturally against the cool brass tiffin handle with real skin compression.
- **0.00–8.00s — SHOT 1 (THE WAIT):** 65mm MCU under the tin roof. Heavy rain falls behind her; at `4.5s` her eyes shift slightly toward offscreen-left as a distant headlight glow reflects on wet rails. `END STATE`: Alert, hopeful gaze locked toward the approaching train. HARD CUT.
- **8.00–15.00s — SHOT 2 (THE TRAIN WIPE):** 35mm cutaway of wet tracks as bright headlights pierce rain mist and a blue-and-silver express train thunders diagonally across frame (`9.5–14.5s`). `END STATE`: Last carriage clearing frame-right, mist swirling. HARD CUT.
- **15.00–23.00s — SHOT 3 (THE RECOGNITION):** 75mm MCU on `@PERSON_REFERENCE` as stray hair settles from the passing wind. Camera dollies slowly inward (`16.0–22.0s`); her tense shoulders drop gently and her eyes widen slightly in quiet recognition. `END STATE`: Softened posture, hands relaxing slightly on the tiffin box. HARD CUT.
- **23.00–30.00s — SHOT 4 (THE REUNION):** `23.00–25.50s` brief over-the-shoulder view across wet tracks of a blurred silhouette with an umbrella on the opposite platform; HARD CUT at `25.50s` to 85mm close-up of `@PERSON_REFERENCE` breaking into a quiet, tear-bright closed-mouth smile, held steady through `30.00s`. `END STATE`: Warm smiling close-up with rain glistening in rim light.
- **END STATE:** Clean, stable composition at `30.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Identical facial identity (`@PERSON_REFERENCE`), deep teal saree, and damp shawl (`@OUTFIT_REFERENCE`) across Shots 1, 3, and 4.
2. Exactly one brass tiffin box held continuously by `@PERSON_REFERENCE`.
3. Never let the train pass directly in front of her face in the same shot (use Shot 2 cutaway to prevent occlusion morphing).
4. Zero dry-looking clothing in rain, zero exaggerated cartoon crying, zero flickering pillars, and zero studio grey backdrop bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Raw production sound only: steady monsoon rain pattering on corrugated tin roof (`0–30s`), distant low train horn at `3.8s`, loud rhythmic steel-on-rail clatter peaking `9.5–14.5s` and fading cleanly, quiet relieved exhale at `26.0s`. No music, no narrator, no dialogue, no subtitles.

## Main Production Prompt

### A. Video Objective
Tell a poignant 30-second visual story of longing and quiet reunion on a rainy railway platform using atmospheric lighting and a passing-train reveal.

### B. Visual Style
Photorealistic indie cinema photographed on ARRI Alexa 35 aesthetic with subtle 35mm film grain and 180-degree shutter motion blur. Palette: warm tungsten amber (`#E6A24C`), deep teal handloom cotton (`#1B4D54`), cool monsoon twilight slate (`#2A3B4C`), and wet concrete reflections (`#161D24`).

### C. Subject Description & Acting Task
One young Indian woman (`@PERSON_REFERENCE`) in her late 20s wearing `@OUTFIT_REFERENCE` (deep teal cotton saree, damp dark wool shawl over left shoulder), holding a small worn brass tiffin carrier with both hands.
- **SCENE DIRECTION (shared, unspoken):** Waiting for someone who might not arrive on the last train.
- **MOTIVE:** She has stood through the downpour for an hour because this reunion matters more than comfort.
- **GOAL:** Spot him stepping off the train before the platform empties.
- **OBSTACLE:** Driving rain, blinding headlights, and the roaring express train blocking her view of the opposite platform.
- **TACTIC:** Hold composure beneath the tin roof; scan the tracks quietly; when the train clears, check the opposite platform through the mist before letting relief show.
- **Gaze & Blink Safety:** Gaze always engaged in scanning the tracks and opposite platform—never a frozen, glassy stare; natural blink cadence and steady breathing continue through every pause.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** `@PERSON_REFERENCE` stands on the near platform (`LEFT-CENTRE`), facing slightly toward screen-right/tracks; cast-iron station pillar behind her left shoulder; corrugated tin roof overhead; wet concrete platform edge and twin steel tracks running diagonally across midground; opposite platform dimly lit in the far misty background.
- **Prop Continuity:** Exactly one woman, one brass tiffin box held in both hands (never set down or duplicated), and one passing train in Shot 2 only. No extra commuters crowding her frame.

### E. Cinematography
65mm–85mm spherical portrait lenses at comfortable eye-level distance for Shots 1, 3, and 4 (keeping complete head, hair, ears, jawline, chin, and shoulders naturally framed); 35mm wide lens for the Shot 2 train cutaway. Slow deliberate dolly-in in Shot 3; hard editorial cuts between shots. Zero digital zoom, zero artificial transitions.

### F. Lighting
Warm overhead `2700K` tungsten practical bulb casting a soft golden pool over `@PERSON_REFERENCE`, cool steel-blue monsoon twilight (`5800K`) filling the background rain mist, and crisp silver rim light catching rain droplets on her damp shawl and stray hair strands.

### G. Motion, Physics & Action Timing
- **Physics:** Heavy monsoon rain streaks with realistic wind angle; wet cotton saree and wool shawl cling naturally with damp weight; loose hair strands stir realistically in the train's wind wake; fingers press naturally against the cool brass tiffin handle with real skin compression.
- **0.00–8.00s — SHOT 1 (THE WAIT):** 65mm MCU under the tin roof. Heavy rain falls behind her; at `4.5s` her eyes shift slightly toward offscreen-left as a distant headlight glow reflects on wet rails. `END STATE`: Alert, hopeful gaze locked toward the approaching train. HARD CUT.
- **8.00–15.00s — SHOT 2 (THE TRAIN WIPE):** 35mm cutaway of wet tracks as bright headlights pierce rain mist and a blue-and-silver express train thunders diagonally across frame (`9.5–14.5s`). `END STATE`: Last carriage clearing frame-right, mist swirling. HARD CUT.
- **15.00–23.00s — SHOT 3 (THE RECOGNITION):** 75mm MCU on `@PERSON_REFERENCE` as stray hair settles from the passing wind. Camera dollies slowly inward (`16.0–22.0s`); her tense shoulders drop gently and her eyes widen slightly in quiet recognition. `END STATE`: Softened posture, hands relaxing slightly on the tiffin box. HARD CUT.
- **23.00–30.00s — SHOT 4 (THE REUNION):** `23.00–25.50s` brief over-the-shoulder view across wet tracks of a blurred silhouette with an umbrella on the opposite platform; HARD CUT at `25.50s` to 85mm close-up of `@PERSON_REFERENCE` breaking into a quiet, tear-bright closed-mouth smile, held steady through `30.00s`. `END STATE`: Warm smiling close-up with rain glistening in rim light.

### H. Audio
Raw production sound only: steady monsoon rain pattering on corrugated tin roof (`0–30s`), distant low train horn at `3.8s`, loud rhythmic steel-on-rail clatter peaking `9.5–14.5s` and fading cleanly, quiet relieved exhale at `26.0s`. No music, no narrator, no dialogue, no subtitles.

### I. Ending
85mm close-up of `@PERSON_REFERENCE` framed in warm `2700K` amber light against cool blue rain bokeh, smiling softly with glistening eyes as a single raindrop falls from the tin roof edge in the out-of-focus foreground, held through `30.00s`.

### J. Negative Instructions & Continuity Lock
1. Identical facial identity (`@PERSON_REFERENCE`), deep teal saree, and damp shawl (`@OUTFIT_REFERENCE`) across Shots 1, 3, and 4.
2. Exactly one brass tiffin box held continuously by `@PERSON_REFERENCE`.
3. Never let the train pass directly in front of her face in the same shot (use Shot 2 cutaway to prevent occlusion morphing).
4. Zero dry-looking clothing in rain, zero exaggerated cartoon crying, zero flickering pillars, and zero studio grey backdrop bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (Generate as 4 chained I2V shots using `@PREVIOUS_SCENE_LAST_FRAME` + `@PERSON_REFERENCE`)

[Shot 1 — 8s I2V] Anchor `@PERSON_REFERENCE` in `@OUTFIT_REFERENCE` (deep teal cotton saree, damp dark shawl) on `@LOCATION_REFERENCE` (rainy heritage railway platform at twilight); do not inherit studio sheet backdrop. Eye-level 65mm medium close-up under a tin roof lit by a warm `2700K` overhead bulb against cool blue rain mist. She clutches a weathered brass tiffin box with both hands, blinking naturally while scanning the wet tracks, then glances toward offscreen-left at 4.5s as faint headlight glow hits the rails. Negative prompt: facial morphing, dry hair/clothes, deformed hands, extra tiffin boxes, flickering station lights. (Generate Shot 2 as a 35mm train cutaway without her face, then re-anchor `@PERSON_REFERENCE` + `@PREVIOUS_SCENE_LAST_FRAME` for Shots 3 and 4.)

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & audio-visual workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE` (3-panel sheet: face/hair/build only, do not inherit studio grey backdrop or poses); `@OUTFIT_REFERENCE` (teal cotton saree, damp shawl); `@LOCATION_REFERENCE` (monsoon railway platform, `#E6A24C` / `#1B4D54` / `#2A3B4C`).
[0.00–8.00s — SHOT 1] 65mm eye-level MCU under tin roof; `@PERSON_REFERENCE` clutches a brass tiffin box in warm tungsten light against heavy monsoon rain, blinking naturally and glancing left at 4.5s toward distant rail glare. END STATE: Alert gaze left. HARD CUT.
[8.00–15.00s — SHOT 2] 35mm trackside cutaway; headlights pierce rain and an express train rushes diagonally across frame. END STATE: Last carriage clearing right. HARD CUT.
[15.00–23.00s — SHOT 3] 75mm MCU slow dolly-in on `@PERSON_REFERENCE`; wind settles stray hair, tense shoulders drop in quiet recognition. END STATE: Softened posture. HARD CUT.
[23.00–30.00s — SHOT 4] Brief OTS silhouette with umbrella across wet tracks, hard cut at 25.5s to 85mm close-up of `@PERSON_REFERENCE` smiling gently with tear-bright eyes, held through 30.00s.
AUDIO (RAW PRODUCTION SOUND ONLY): Rain on tin roof, distant horn at 3.8s, passing rail clatter 9.5–14.5s, quiet exhale at 26.0s. No music, no narrator, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference + Start/End Frame workflows)

Lock `@PERSON_REFERENCE` via `Bind Face Subject` and `@OUTFIT_REFERENCE` via Omni Reference (exclude any studio sheet background). Generate 4 sequential clips with hard cuts: Shot 1 (65mm MCU) waiting under a rainy station bulb holding a brass tiffin box; Shot 2 (35mm cutaway) express train rushing past wet tracks; Shot 3 (75mm slow dolly-in) wind settling hair as her shoulders relax in recognition; Shot 4 (85mm close-up) warm, tear-bright closed-mouth smile in `2700K` rim light. Maintain identical facial proportions, saree drape, and brass tiffin box across every cut.

## How to Generate

1. **Pre-generation preparation:** Build a 3-panel 16:9 character sheet for `@PERSON_REFERENCE` (front face erased, back, portrait) and a location plate for `@LOCATION_REFERENCE`.
2. **Reference images:** Re-attach `@PERSON_REFERENCE` on Shots 1, 3, and 4 so facial identity never drifts.
3. **Initial image / last frame:** Use `@PREVIOUS_SCENE_LAST_FRAME` between Shot 3 and Shot 4 for seamless emotional continuity.
4. **Main action & subject movement:** Use the `Acting Task` (restrained scanning -> quiet shoulder drop -> gentle closed-mouth smile) rather than exaggerated crying.
5. **Camera & lighting control:** Keep `2700K` warm key vs. `5800K` cool twilight rain consistent across all shots.
6. **Continuity & iteration:** Always isolate the passing train in Shot 2 as a cutaway; never let the train occlude `@PERSON_REFERENCE` mid-shot.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Replacing vague emotional adjectives with playable `Acting Task` beats (`MOTIVE`, `GOAL`, `OBSTACLE`, `TACTIC`) and `Gaze/Blink Safety` eliminates the stiff "mannequin stare" common in AI drama.

## Recommended Settings

- **Happy Wan:** 16:9 720p/1080p, 4 chained I2V clips (re-anchor `@PERSON_REFERENCE` for Shot 3).
- **Seedance:** Multi-shot narrative mode with `@PERSON_REFERENCE` and raw production sound on 2.5+.
- **Kling:** `Bind Face Subject` enabled on Shots 1, 3, and 4; 16:9 aspect ratio.

## Common Mistakes

- **Letting a train pass directly in front of the character in one shot:** Occlusion triggers face morphing when the subject reappears. Always use a cutaway.

## Improvement Tips

- **Pass 2:** Add *"subtle foreground raindrop falling off tin roof edge in Shot 4"* for cinematic depth.
- **Pass 3:** Apply 2.39:1 letterbox framing in post-production.

## Research References

- Classic railway platform dramatic reveal & monsoon atmospheric cinematography patterns (Vimeo narrative shorts & Indian indie cinema aesthetics), Research Date: 2026-12-30, Observed technique: Cutaway occlusion-wipe transitions paired with warm/cool practical contrast; transformed into an original 30-second reunion vignette.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# PC-001: Botanical Serum Miniature Monolith Reveal

Category: 01. AI Product Commercials
Subcategory: Skincare & Luxury Tabletop
Concept ID: PC-001
Target Audience: D2C skincare founders, beauty brand marketers, and commercial AI filmmakers
Recommended Platform: Instagram Reels / YouTube Shorts / Brand Landing Page
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A matte-glass botanical serum bottle stands like a towering architectural monolith inside a miniature rain-slicked basalt canyon. A dedicated 85mm macro probe-style camera glides inches above wet volcanic stone and moss, rising past a golden droplet crown suspended in slow motion to reveal the crisp product label.

## Creative Objective

Position an everyday skincare serum as a tactile, elemental luxury object by replacing sterile studio packshots with a miniature natural ecosystem.

## Why This Concept Works

Viewers experience digital fatigue from flat white-background product renders. Miniature world-building combined with high-speed fluid physics creates immediate sensory curiosity in the first two seconds: the brain registers monumental scale before realizing it is looking at a 30ml dropper bottle.

## Visual Hook

In the opening 2 seconds (`0.00–2.00s`), the camera skims 2 centimeters above dark wet basalt stones as a single golden serum droplet falls in ultra-slow motion, forming a glowing liquid crown beside the bottle base.

## Required References

- **Active References & Priority:**
  - `@PRODUCT_REFERENCE` — Front-facing high-resolution studio photo of the serum bottle. Controls exact glass silhouette, dropper cap geometry, and front label typography only.
  - `@LOCATION_REFERENCE` — Wet dark basalt and emerald moss miniature diorama keyframe. Controls stone texture, moss placement, and ambient color palette only.
  - **Do Not Inherit:** Do not inherit sterile studio backgrounds, harsh product-sheet reflections, or static packshot framing from `@PRODUCT_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16 (social) or 16:9 (landing page), 24fps base motion with 120fps fluid-physics feel
- Pre-generated 1080p+ starting keyframe (`@LOCATION_REFERENCE` + `@PRODUCT_REFERENCE` composite) for label fidelity
- Raw production foley only (no background music unless added in final edit)

## Production Assets Summary

- **Characters Required:** 0 human characters (product/environment-focused visual storytelling)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Wet dark basalt and emerald moss miniature diorama keyframe. Controls stone texture, moss placement, and ambient color palette only.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Front-facing high-resolution studio photo of the serum bottle. Controls exact glass silhouette, dropper cap geometry, and front label typography only.)
- **Total Scenes Required:** 3 scene(s) (Scene 1: 0.00–5.00s, Scene 2: 5.00–10.00s, Scene 3: 10.00–15.00s)

## Character Sheet Prompt

> **Purpose:** This concept is product/environment-driven without a human lead. Generate a clean 3-panel 16:9 **Hero Object / Product Turnaround Sheet** (`@PRODUCT_REFERENCE`) before generating any video scenes.

ONE WIDE 16:9 PRODUCT TURNAROUND SHEET containing THREE views of the exact same hero subject (Front-facing high-resolution studio photo of the serum bottle. Controls exact glass silhouette, dropper cap geometry, and front label typography only.) arranged across a single continuous seamless mid-grey studio backdrop (`#8D8F91` wall blending smoothly into `#7A7C7E` floor), with NO panel borders, NO dividing lines, and NO studio equipment anywhere in frame:
- **LEFT THIRD:** Straight-on front hero view at eye level, showing exact silhouette, surface finish, and typography/proportions.
- **CENTER THIRD:** 45-degree three-quarter side profile at identical scale and ground line, revealing depth, edges, and hardware.
- **RIGHT THIRD:** Rear/detail close-up crop highlighting material grain, seams, and physical craftsmanship.
- **MATERIAL & STYLE LOCK:** Photorealistic high-end live-action tabletop commercial photographed on ARRI Alexa 35 aesthetic with subtle organic grain and controlled highlights. Palette: deep obsidian basalt (`#141618`), damp slate (`#3A4046`), emerald cushion moss (`#2E5A36`), and luminous amber-gold serum (`#D99B26`). Soft 360-degree tent lighting with neutral white balance, 85mm rectilinear macro-normal lens at f/8, razor-sharp focus across all three views.

## Location Sheet Prompt

> **Purpose:** Generate an empty, clean `@LOCATION_REFERENCE` set still captured moments before talent enters, locking architecture, materials, stationary props, and light.

A straight-on, eye-level wide architectural still in 9:16 of the empty set: Wet dark basalt and emerald moss miniature diorama keyframe. Controls stone texture, moss placement, and ambient color palette only.. **SPATIAL LAYOUT & SURFACES:** - **Physical Geography:** Bottle centered in the midground on a flat dark basalt slab; shallow reflective water film in the immediate foreground-left (`8cm` in front of the bottle); damp emerald cushion moss framing the right rock ridge; dark out-of-focus canyon stones in the far background.
- **Prop Continuity:** Exactly one serum bottle, one attached dropper cap (never detached), and one shallow water pool. No extra bottles, floating caps, or props enter the frame. Every prop rests completely stationary in its assigned position; zero people, zero moving pets, zero stray cables, and zero readable accidental text or watermarks. **OPTICS & PERSPECTIVE:** Shot on a 28mm–35mm full-frame-equivalent rectilinear lens with straight verticals, natural perspective, and deep clarity across foreground and background (no anamorphic stretch or lens flare streaks). **LIGHTING & PALETTE:** Hard warm-amber directional backlight (`3200K`) positioned behind the bottle to create glowing internal liquid refraction, balanced by soft cool-slate fill light (`5600K`) from camera-left, crisp vertical white rim light along the glass edges, and dark negative fill on camera-right to sculpt clean specular reflections without glare. **LOOK & GRADE:** Photorealistic high-end live-action tabletop commercial photographed on ARRI Alexa 35 aesthetic with subtle organic grain and controlled highlights. Palette: deep obsidian basalt (`#141618`), damp slate (`#3A4046`), emerald cushion moss (`#2E5A36`), and luminous amber-gold serum (`#D99B26`). HEX PALETTE ANCHORS: `["#EFE9DD", "#C9A97A", "#6B5F55", "#2E2A28"]`.

## Scene Breakdown

Scene 1 (`0.00–5.00s`):
Duration: 5 seconds.
Description: Low table-level 85mm macro probe glide skimming 2cm above wet basalt pebbles toward the bottle base as a golden droplet impacts a shallow pool. `END STATE`: Liquid crown at peak symmetry beside the lower glass cylinder.

Scene 2 (`5.00–10.00s`):
Duration: 5 seconds.
Description: Continuous upward 35-degree crane-arc around the glass cylinder as warm amber liquid refracts directional backlight and mist curls behind the bottle. `END STATE`: Camera reaching eye-level 3/4 front alignment with sharp label focus.

Scene 3 (`10.00–15.00s`):
Duration: 5 seconds.
Description: Deceleration into a locked centered hero medium-close-up packshot; fine mist drifts slowly behind the silhouette. `END STATE`: Rock-steady centered hero frame held through 15.00s with clean upper-frame space for brand typography.

## Scene-by-Scene Production Prompts

### Scene 1 Prompt (`0.00–5.00s`)

**ACTIVE REFERENCES & PRIORITY:**
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Wet dark basalt and emerald moss miniature diorama keyframe. Controls stone texture, moss placement, and ambient color palette only.; camera framing comes from this prompt).
- `@PRODUCT_REFERENCE`: Hero product geometry, finish, and label lock (Front-facing high-resolution studio photo of the serum bottle. Controls exact glass silhouette, dropper cap geometry, and front label typography only.).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** Bottle centered in the midground on a flat dark basalt slab; shallow reflective water film in the immediate foreground-left (`8cm` in front of the bottle); damp emerald cushion moss framing the right rock ridge; dark out-of-focus canyon stones in the far background.
- **Prop Continuity:** Exactly one serum bottle, one attached dropper cap (never detached), and one shallow water pool. No extra bottles, floating caps, or props enter the frame.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic high-end live-action tabletop commercial photographed on ARRI Alexa 35 aesthetic with subtle organic grain and controlled highlights. Palette: deep obsidian basalt (`#141618`), damp slate (`#3A4046`), emerald cushion moss (`#2E5A36`), and luminous amber-gold serum (`#D99B26`). Camera/Optics: Dedicated 85mm macro probe-lens perspective starting 2 centimeters above the wet stone floor, shallow depth of field. Single continuous physically achievable camera trajectory: low-level forward tracking glide transitioning smoothly into a 35-degree upward orbiting crane arc, with a controlled rack focus from the foreground droplet splash to the crisp front label. No digital zoom, no abrupt shake, no artificial morph transitions. Lighting: Hard warm-amber directional backlight (`3200K`) positioned behind the bottle to create glowing internal liquid refraction, balanced by soft cool-slate fill light (`5600K`) from camera-left, crisp vertical white rim light along the glass edges, and dark negative fill on camera-right to sculpt clean specular reflections without glare.

**SUBJECT & MOTION TASK:**
- **PRIMARY ACTION:** Execute Scene 1 (Duration: 5 seconds. Description: Low table-level 85mm macro probe glide skimming 2cm above wet basalt pebbles toward the bottle base as a golden droplet impacts a shallow pool. `END STATE`: Liquid crown at peak symmetry beside the lower glass cylinder.) with realistic physical weight, inertia, and micro-detail.

**ACTION TIMING & SHOT LIST:**
- **0.00–5.00s — SCENE 1 BEAT:** Duration: 5 seconds. Description: Low table-level 85mm macro probe glide skimming 2cm above wet basalt pebbles toward the bottle base as a golden droplet impacts a shallow pool. `END STATE`: Liquid crown at peak symmetry beside the lower glass cylinder.
- **MOTION PROGRESSION:** - **Physics:** Real high-viscosity liquid behavior (dense, honey-like golden serum falling under gravity, forming a cohesive translucent splash crown with surface tension before settling); mist drifts slowly with realistic air buoyancy; glass remains 100% rigid with true optical refraction and condensation beads clinging to the surface.
- **0.00–5.00s — SHOT 1 (THE DROPLET IMPACT):** Camera skims forward at 2cm height over wet basalt pebbles while a single viscous golden serum droplet falls from above and impacts the shallow foreground pool in 120fps slow-motion feel, throwing a symmetrical translucent liquid crown. `END STATE`: Liquid crown at peak height, bottle base filling lower-center frame.
- **5.00–10.00s — SHOT 2 (THE MONOLITH ASCENT):** Camera arcs smoothly upward and 35 degrees toward center front along the frosted glass body; rack focus locks onto the front label as warm backlight illuminates the amber serum and fine mist curls behind the silhouette. `END STATE`: Eye-level 3/4 hero angle with full label legibility.
- **10.00–15.00s — SHOT 3 (THE HERO HOLD):** Camera decelerates smoothly to a complete stop in a centered vertical hero frame; subtle mist continues drifting behind the stationary bottle through `15.00s`. `END STATE`: Clean, motionless centered hero packshot ready for brand title overlay.
- **END STATE:** Clean, stable composition at `5.00s` ready for a hard editorial cut / `@PREVIOUS_SCENE_LAST_FRAME` handoff to the next scene.

**PHYSICS & CONTINUITY LOCK:**
1. Exactly one serum bottle (`@PRODUCT_REFERENCE`) with attached matte-black dropper cap throughout all 15 seconds.
2. Zero warped or unreadable label text, melting glass geometry, or plastic-looking reflections.
3. Zero extra bottles, detached caps, or human hands entering the frame.
4. No flickering specular highlights, no CGI shimmer, and no studio grey backdrop bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Raw production foley only: deep, resonant slow-motion liquid droplet impact at `1.8s`, delicate wet stone ambience, and soft airy shimmer as mist rises. No music, no narrator, no subtitles.

### Scene 2 Prompt (`5.00–10.00s`)

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 1 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Wet dark basalt and emerald moss miniature diorama keyframe. Controls stone texture, moss placement, and ambient color palette only.; camera framing comes from this prompt).
- `@PRODUCT_REFERENCE`: Hero product geometry, finish, and label lock (Front-facing high-resolution studio photo of the serum bottle. Controls exact glass silhouette, dropper cap geometry, and front label typography only.).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** Bottle centered in the midground on a flat dark basalt slab; shallow reflective water film in the immediate foreground-left (`8cm` in front of the bottle); damp emerald cushion moss framing the right rock ridge; dark out-of-focus canyon stones in the far background.
- **Prop Continuity:** Exactly one serum bottle, one attached dropper cap (never detached), and one shallow water pool. No extra bottles, floating caps, or props enter the frame.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic high-end live-action tabletop commercial photographed on ARRI Alexa 35 aesthetic with subtle organic grain and controlled highlights. Palette: deep obsidian basalt (`#141618`), damp slate (`#3A4046`), emerald cushion moss (`#2E5A36`), and luminous amber-gold serum (`#D99B26`). Camera/Optics: Dedicated 85mm macro probe-lens perspective starting 2 centimeters above the wet stone floor, shallow depth of field. Single continuous physically achievable camera trajectory: low-level forward tracking glide transitioning smoothly into a 35-degree upward orbiting crane arc, with a controlled rack focus from the foreground droplet splash to the crisp front label. No digital zoom, no abrupt shake, no artificial morph transitions. Lighting: Hard warm-amber directional backlight (`3200K`) positioned behind the bottle to create glowing internal liquid refraction, balanced by soft cool-slate fill light (`5600K`) from camera-left, crisp vertical white rim light along the glass edges, and dark negative fill on camera-right to sculpt clean specular reflections without glare.

**SUBJECT & MOTION TASK:**
- **PRIMARY ACTION:** Execute Scene 2 (Duration: 5 seconds. Description: Continuous upward 35-degree crane-arc around the glass cylinder as warm amber liquid refracts directional backlight and mist curls behind the bottle. `END STATE`: Camera reaching eye-level 3/4 front alignment with sharp label focus.) with realistic physical weight, inertia, and micro-detail.

**ACTION TIMING & SHOT LIST:**
- **5.00–10.00s — SCENE 2 BEAT:** Duration: 5 seconds. Description: Continuous upward 35-degree crane-arc around the glass cylinder as warm amber liquid refracts directional backlight and mist curls behind the bottle. `END STATE`: Camera reaching eye-level 3/4 front alignment with sharp label focus.
- **MOTION PROGRESSION:** - **Physics:** Real high-viscosity liquid behavior (dense, honey-like golden serum falling under gravity, forming a cohesive translucent splash crown with surface tension before settling); mist drifts slowly with realistic air buoyancy; glass remains 100% rigid with true optical refraction and condensation beads clinging to the surface.
- **0.00–5.00s — SHOT 1 (THE DROPLET IMPACT):** Camera skims forward at 2cm height over wet basalt pebbles while a single viscous golden serum droplet falls from above and impacts the shallow foreground pool in 120fps slow-motion feel, throwing a symmetrical translucent liquid crown. `END STATE`: Liquid crown at peak height, bottle base filling lower-center frame.
- **5.00–10.00s — SHOT 2 (THE MONOLITH ASCENT):** Camera arcs smoothly upward and 35 degrees toward center front along the frosted glass body; rack focus locks onto the front label as warm backlight illuminates the amber serum and fine mist curls behind the silhouette. `END STATE`: Eye-level 3/4 hero angle with full label legibility.
- **10.00–15.00s — SHOT 3 (THE HERO HOLD):** Camera decelerates smoothly to a complete stop in a centered vertical hero frame; subtle mist continues drifting behind the stationary bottle through `15.00s`. `END STATE`: Clean, motionless centered hero packshot ready for brand title overlay.
- **END STATE:** Clean, stable composition at `10.00s` ready for a hard editorial cut / `@PREVIOUS_SCENE_LAST_FRAME` handoff to the next scene.

**PHYSICS & CONTINUITY LOCK:**
1. Exactly one serum bottle (`@PRODUCT_REFERENCE`) with attached matte-black dropper cap throughout all 15 seconds.
2. Zero warped or unreadable label text, melting glass geometry, or plastic-looking reflections.
3. Zero extra bottles, detached caps, or human hands entering the frame.
4. No flickering specular highlights, no CGI shimmer, and no studio grey backdrop bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Raw production foley only: deep, resonant slow-motion liquid droplet impact at `1.8s`, delicate wet stone ambience, and soft airy shimmer as mist rises. No music, no narrator, no subtitles.

### Scene 3 Prompt (`10.00–15.00s`)

**ACTIVE REFERENCES & PRIORITY:**
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump.
- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock (Wet dark basalt and emerald moss miniature diorama keyframe. Controls stone texture, moss placement, and ambient color palette only.; camera framing comes from this prompt).
- `@PRODUCT_REFERENCE`: Hero product geometry, finish, and label lock (Front-facing high-resolution studio photo of the serum bottle. Controls exact glass silhouette, dropper cap geometry, and front label typography only.).

**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**
- **Physical Geography:** Bottle centered in the midground on a flat dark basalt slab; shallow reflective water film in the immediate foreground-left (`8cm` in front of the bottle); damp emerald cushion moss framing the right rock ridge; dark out-of-focus canyon stones in the far background.
- **Prop Continuity:** Exactly one serum bottle, one attached dropper cap (never detached), and one shallow water pool. No extra bottles, floating caps, or props enter the frame.

**VISUAL STYLE, OPTICS & LIGHTING:**
Photorealistic high-end live-action tabletop commercial photographed on ARRI Alexa 35 aesthetic with subtle organic grain and controlled highlights. Palette: deep obsidian basalt (`#141618`), damp slate (`#3A4046`), emerald cushion moss (`#2E5A36`), and luminous amber-gold serum (`#D99B26`). Camera/Optics: Dedicated 85mm macro probe-lens perspective starting 2 centimeters above the wet stone floor, shallow depth of field. Single continuous physically achievable camera trajectory: low-level forward tracking glide transitioning smoothly into a 35-degree upward orbiting crane arc, with a controlled rack focus from the foreground droplet splash to the crisp front label. No digital zoom, no abrupt shake, no artificial morph transitions. Lighting: Hard warm-amber directional backlight (`3200K`) positioned behind the bottle to create glowing internal liquid refraction, balanced by soft cool-slate fill light (`5600K`) from camera-left, crisp vertical white rim light along the glass edges, and dark negative fill on camera-right to sculpt clean specular reflections without glare.

**SUBJECT & MOTION TASK:**
- **PRIMARY ACTION:** Execute Scene 3 (Duration: 5 seconds. Description: Deceleration into a locked centered hero medium-close-up packshot; fine mist drifts slowly behind the silhouette. `END STATE`: Rock-steady centered hero frame held through 15.00s with clean upper-frame space for brand typography.) with realistic physical weight, inertia, and micro-detail.

**ACTION TIMING & SHOT LIST:**
- **10.00–15.00s — SCENE 3 BEAT:** Duration: 5 seconds. Description: Deceleration into a locked centered hero medium-close-up packshot; fine mist drifts slowly behind the silhouette. `END STATE`: Rock-steady centered hero frame held through 15.00s with clean upper-frame space for brand typography.
- **MOTION PROGRESSION:** - **Physics:** Real high-viscosity liquid behavior (dense, honey-like golden serum falling under gravity, forming a cohesive translucent splash crown with surface tension before settling); mist drifts slowly with realistic air buoyancy; glass remains 100% rigid with true optical refraction and condensation beads clinging to the surface.
- **0.00–5.00s — SHOT 1 (THE DROPLET IMPACT):** Camera skims forward at 2cm height over wet basalt pebbles while a single viscous golden serum droplet falls from above and impacts the shallow foreground pool in 120fps slow-motion feel, throwing a symmetrical translucent liquid crown. `END STATE`: Liquid crown at peak height, bottle base filling lower-center frame.
- **5.00–10.00s — SHOT 2 (THE MONOLITH ASCENT):** Camera arcs smoothly upward and 35 degrees toward center front along the frosted glass body; rack focus locks onto the front label as warm backlight illuminates the amber serum and fine mist curls behind the silhouette. `END STATE`: Eye-level 3/4 hero angle with full label legibility.
- **10.00–15.00s — SHOT 3 (THE HERO HOLD):** Camera decelerates smoothly to a complete stop in a centered vertical hero frame; subtle mist continues drifting behind the stationary bottle through `15.00s`. `END STATE`: Clean, motionless centered hero packshot ready for brand title overlay.
- **END STATE:** Clean, stable composition at `15.00s` ready for final hold and clean post-production end-card placement.

**PHYSICS & CONTINUITY LOCK:**
1. Exactly one serum bottle (`@PRODUCT_REFERENCE`) with attached matte-black dropper cap throughout all 15 seconds.
2. Zero warped or unreadable label text, melting glass geometry, or plastic-looking reflections.
3. Zero extra bottles, detached caps, or human hands entering the frame.
4. No flickering specular highlights, no CGI shimmer, and no studio grey backdrop bleed.

**AUDIO — RAW PRODUCTION SOUND:**
Raw production foley only: deep, resonant slow-motion liquid droplet impact at `1.8s`, delicate wet stone ambience, and soft airy shimmer as mist rises. No music, no narrator, no subtitles.

## Main Production Prompt

### A. Video Objective
Communicate tactile luxury, purity, and elemental botanical potency for a 30ml glass serum bottle commercial.

### B. Visual Style
Photorealistic high-end live-action tabletop commercial photographed on ARRI Alexa 35 aesthetic with subtle organic grain and controlled highlights. Palette: deep obsidian basalt (`#141618`), damp slate (`#3A4046`), emerald cushion moss (`#2E5A36`), and luminous amber-gold serum (`#D99B26`).

### C. Subject Description & Acting Task
One 30ml frosted amber-and-clear glass botanical serum bottle (`@PRODUCT_REFERENCE`) with a brushed matte-black dropper cap and crisp minimalist typography on the front label. The bottle stands upright, completely stationary, anchored on flat wet volcanic basalt rock.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** Bottle centered in the midground on a flat dark basalt slab; shallow reflective water film in the immediate foreground-left (`8cm` in front of the bottle); damp emerald cushion moss framing the right rock ridge; dark out-of-focus canyon stones in the far background.
- **Prop Continuity:** Exactly one serum bottle, one attached dropper cap (never detached), and one shallow water pool. No extra bottles, floating caps, or props enter the frame.

### E. Cinematography
Dedicated 85mm macro probe-lens perspective starting 2 centimeters above the wet stone floor, shallow depth of field. Single continuous physically achievable camera trajectory: low-level forward tracking glide transitioning smoothly into a 35-degree upward orbiting crane arc, with a controlled rack focus from the foreground droplet splash to the crisp front label. No digital zoom, no abrupt shake, no artificial morph transitions.

### F. Lighting
Hard warm-amber directional backlight (`3200K`) positioned behind the bottle to create glowing internal liquid refraction, balanced by soft cool-slate fill light (`5600K`) from camera-left, crisp vertical white rim light along the glass edges, and dark negative fill on camera-right to sculpt clean specular reflections without glare.

### G. Motion, Physics & Action Timing
- **Physics:** Real high-viscosity liquid behavior (dense, honey-like golden serum falling under gravity, forming a cohesive translucent splash crown with surface tension before settling); mist drifts slowly with realistic air buoyancy; glass remains 100% rigid with true optical refraction and condensation beads clinging to the surface.
- **0.00–5.00s — SHOT 1 (THE DROPLET IMPACT):** Camera skims forward at 2cm height over wet basalt pebbles while a single viscous golden serum droplet falls from above and impacts the shallow foreground pool in 120fps slow-motion feel, throwing a symmetrical translucent liquid crown. `END STATE`: Liquid crown at peak height, bottle base filling lower-center frame.
- **5.00–10.00s — SHOT 2 (THE MONOLITH ASCENT):** Camera arcs smoothly upward and 35 degrees toward center front along the frosted glass body; rack focus locks onto the front label as warm backlight illuminates the amber serum and fine mist curls behind the silhouette. `END STATE`: Eye-level 3/4 hero angle with full label legibility.
- **10.00–15.00s — SHOT 3 (THE HERO HOLD):** Camera decelerates smoothly to a complete stop in a centered vertical hero frame; subtle mist continues drifting behind the stationary bottle through `15.00s`. `END STATE`: Clean, motionless centered hero packshot ready for brand title overlay.

### H. Audio
Raw production foley only: deep, resonant slow-motion liquid droplet impact at `1.8s`, delicate wet stone ambience, and soft airy shimmer as mist rises. No music, no narrator, no subtitles.

### I. Ending
Centered hero packshot of `@PRODUCT_REFERENCE` held rock-steady from `12.50s` to `15.00s` with crisp label typography, glistening moisture beads on glass, and clean negative space above the dropper cap for post-production branding.

### J. Negative Instructions & Continuity Lock
1. Exactly one serum bottle (`@PRODUCT_REFERENCE`) with attached matte-black dropper cap throughout all 15 seconds.
2. Zero warped or unreadable label text, melting glass geometry, or plastic-looking reflections.
3. Zero extra bottles, detached caps, or human hands entering the frame.
4. No flickering specular highlights, no CGI shimmer, and no studio grey backdrop bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (Wan 2.1 / Wan 2.2 I2V workflows)

Animate the starting keyframe of `@PRODUCT_REFERENCE` (frosted amber glass serum bottle) anchored on wet dark basalt stone and emerald moss. Do not inherit any studio background. Maintain strict fidelity to bottle silhouette, attached dropper cap, and front label typography. `0–5s`: Begin with an 85mm macro probe-lens glide 2cm above wet basalt pebbles as a single viscous golden droplet impacts a shallow foreground pool in 120fps slow motion, forming a delicate symmetrical liquid crown. `5–10s`: Smoothly arc upward 35 degrees into eye-level alignment while warm amber backlight refracts through the serum and soft mist curls behind the bottle. `10–15s`: Decelerate into a locked centered hero packshot held steady. Negative prompt: warped label text, melting glass, detached cap, extra bottles, plastic reflections, flickering highlights, abrupt camera jumps.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & audio-visual workflows)

ACTIVE REFERENCES: `@PRODUCT_REFERENCE` (bottle silhouette, cap, and label typography only; do not inherit studio background); `@LOCATION_REFERENCE` (wet basalt canyon, moss, `#141618` / `#D99B26` palette).
[0.00–5.00s — SHOT 1] Dedicated 85mm macro probe-lens tracking glide 2cm above wet volcanic basalt pebbles and emerald moss toward `@PRODUCT_REFERENCE`; a viscous golden serum droplet falls in 120fps slow motion into the foreground pool, throwing a symmetrical backlit amber crown. END STATE: Liquid crown at peak height, bottle base centered.
[5.00–15.00s — SHOT 2] Continuous smooth upward crane-arc (35 degrees max) around `@PRODUCT_REFERENCE`, rack-focusing onto the crisp front label as warm backlight glows through the amber glass and mist curls behind. Decelerate smoothly into a rock-steady centered hero packshot held motionless from 12.50s to 15.00s.
AUDIO (RAW FOLEY ONLY): Deep resonant slow-motion droplet impact at 1.8s, subtle damp stone ambience, soft rising air shimmer. No music, no narrator, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling 1.6 / 2.x Image-to-Video & Omni Reference workflows)

Anchor `@PRODUCT_REFERENCE` via Omni Reference inside the wet basalt miniature canyon keyframe (exclude any studio backdrop). Execute a single continuous 85mm macro camera trajectory: start 2cm above the mossy stone floor as a viscous golden serum droplet creates a suspended liquid crown in slow motion, then crane smoothly upward and arc 30 degrees to eye-level front alignment. Maintain rigid glass geometry, attached dropper cap, and sharp label typography with warm amber backlight, negative fill on camera-right, and slow background mist. End on a locked, motionless centered hero packshot.

## How to Generate

1. **Pre-generation preparation:** Photograph or render `@PRODUCT_REFERENCE` front-on, then composite it onto a wet basalt-and-moss miniature surface (`@LOCATION_REFERENCE`) at 1080p+.
2. **Reference images:** Upload the composite keyframe as the starting image (I2V), and attach `@PRODUCT_REFERENCE` as an element/product reference where supported (Kling Omni Reference / Seedance `@`).
3. **Initial image / last frame:** Starting image is mandatory to protect label typography; a separate last frame is optional.
4. **Main action & subject movement:** Keep the bottle completely rigid and stationary; confine all physics to the viscous droplet splash, rising mist, and smooth camera arc.
5. **Camera & lighting control:** Specify one continuous trajectory (low glide into <=35° upward arc) and explicit backlighting + negative fill so glass refracts naturally.
6. **Continuity & iteration:** If label text blurs in Pass 1, reduce orbit angle from 35° to 15° and lengthen the final hero hold.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Explicitly forbidding `@PRODUCT_REFERENCE` studio background inheritance prevents grey backdrop bleed, while specifying negative fill and `3200K` backlighting forces realistic glass refraction instead of flat grey reflections.

## Recommended Settings

- **Happy Wan:** I2V mode, 720p/1080p, 5s per clip chained via `@PREVIOUS_SCENE_LAST_FRAME` for 15s total.
- **Seedance:** Multimodal I2V with `@PRODUCT_REFERENCE` tag, 1080p+, raw foley audio enabled on 2.5+.
- **Kling:** Image-to-Video with Omni Reference lock, 5s–10s segments chained cleanly.

## Common Mistakes

- **Running pure Text-to-Video for branded bottles:** Produces gibberish label text. Always anchor with an I2V keyframe.
- **Orbiting 180 degrees around the bottle:** Forces the model to hallucinate unseen label backs. Keep arcs under 35°.

## Improvement Tips

- **Pass 2:** Add *"dense honey-like surface tension on the golden droplet crown"* if droplets scatter too chaotically.
- **Pass 3:** Extract the `10.00s` frame as `@PREVIOUS_SCENE_LAST_FRAME` for a clean 5-second locked-off hero end-card.

## Research References

- Macro product cinematography & miniature diorama tabletop trends (Behance / Vimeo commercial patterns), Research Date: 2026-12-30, Observed technique: Probe-lens skimming through tactile miniature environments with backlit high-speed liquid coronas; transformed into an original botanical serum monolith concept.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

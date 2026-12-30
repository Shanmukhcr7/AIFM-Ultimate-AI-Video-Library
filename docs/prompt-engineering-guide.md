# Prompt Engineering Guide

Great AI video generation is **directed**, not guessed. One-line prompts leave camera, lighting, physics, acting, and continuity to random chance.

## The AIFM Production Prompt Architecture

Beyond basic subject-and-camera descriptions, professional AI filmmaking requires **reference discipline, spatial geography, acting motivation, physical material behavior, timestamped shot timing, and continuity locks**.

### 1. Reference Priority & "Do Not Inherit" Rules
When supplying character sheets (`@PERSON_REFERENCE`), location sheets (`@LOCATION_REFERENCE`), or previous-scene frames (`@PREVIOUS_SCENE_LAST_FRAME`), explicitly state what each reference controls and what must **not** be copied:
- **Character Sheet:** Controls facial identity, hair, build, and wardrobe only. *Do not inherit studio grey backdrops, panel divisions, reference poses, or photographic layouts.*
- **Location Sheet:** Controls architectural geometry, materials, palette (including HEX references where helpful), and lighting direction. *Framing and camera position come from the video prompt, not the sheet.*
- **Previous Scene Last Frame:** Controls opening composition, prop state, and lighting continuity.

### 2. Physical Geography & Prop Continuity
Lock fixed spatial positions (`LEFT`, `RIGHT`, `FAR CENTRE`, `NEAR SIDE`) so hard editorial cuts can change camera angles without characters or props teleporting across the frame. Specify exact prop counts and states (e.g., *"exactly one remaining crust; three stationary dipping bowls"*).

### 3. Acting Task Direction (For Human & Character Scenes)
Instead of vague emotion words (*"looks sad"* or *"acts funny"*), direct characters with playable dramatic tasks:
- **SCENE DIRECTION (shared, unspoken):** What the scene is really about beneath the surface.
- **MOTIVE:** The character's internal fuel.
- **GOAL:** What they are trying to achieve in the moment.
- **OBSTACLE:** What resists them.
- **TACTIC + Moment-to-moment beats:** Specific eye-line shifts, pauses, and micro-actions.
- **Gaze & Blink Safety:** *"Gaze always engaged in the task — never a frozen, glassy, unfocused stare; natural blink cadence."*

### 4. Physics & Material Behavior
Describe how real-world mass, skin, hair, fabric, liquid, and surfaces respond to movement: fabric creasing over joints, hair follow-through, liquid viscosity, soft contact shadows, and weight transfer.

### 5. Timestamped Action Timing & `END STATE`
Break multi-shot clips into exact second-by-second beats (`0.00–1.65s — SHOT 1`, `1.65–3.55s — SHOT 2`), specifying lens focal length, camera movement, dialogue timestamps, and an explicit **`END STATE`** before every hard cut.

### 6. Raw Production Sound & Negative Audio Locks
Specify exact room tone, foley, and single-utterance dialogue timing. Explicitly forbid unwanted additions when not desired: *"No music. No narrator. No additional dialogue. No overlapping speech. No subtitles."*

### 7. Continuity Lock
End every production prompt with non-negotiable invariants (exact character count, prop state, wardrobe lock, no facial blending, no extra hands, no CGI appearance).

---

## The 10-Part Production Prompt Structure

| Section | Purpose | What to Specify |
| :--- | :--- | :--- |
| **A. Video Objective** | Aligns creative intent | What the clip must communicate in 1–2 sentences |
| **B. Visual Style** | Sets look & grade | Photorealistic vs. stylised, colour palette (HEX if locked), lens/film character |
| **C. Subject Description** | Prevents identity drift | Reference priority, exclusions, wardrobe, build, and Acting Task |
| **D. Environment** | Grounds the scene | Location lock, physical geography (`LEFT`/`RIGHT`/`CENTRE`), prop continuity |
| **E. Cinematography** | Directs the lens | Exact focal lengths (`28mm`, `50mm`, `65–85mm`, `85mm macro`), camera height, cuts |
| **F. Lighting** | Shapes depth & realism | Key, fill, rim, practicals, shadow quality, specular control |
| **G. Motion, Physics & Action Timing** | Controls physics & beats | Material physics + timestamped shot-by-shot beats with `END STATE` |
| **H. Audio** | Synchronizes sound | Room tone, foley, exact dialogue timestamps, negative audio locks |
| **I. Ending** | Lands the final frame | Final frame composition, hold duration, clean title/brand space |
| **J. Negative Instructions & Continuity Lock** | Prevents artifacts | Targeted visual/anatomy/prop invariants across the full timeline |

---

## Choosing the Right Generation Workflow

- **Text-to-Video (T2V):** Best for atmospheric B-roll, surreal concepts, or rapid ideation when no specific product/person lock is required.
- **Image-to-Video (I2V):** Best for commercial quality. Generate a high-resolution keyframe first, lock composition and lighting, then animate it.
- **Reference-to-Video:** Best when a specific product (`@PRODUCT_REFERENCE`), person (`@PERSON_REFERENCE`), or outfit (`@OUTFIT_REFERENCE`) must stay consistent across angles.
- **First-Frame & Last-Frame:** Best for controlled transitions, transformations, and camera arcs with a known start and end state.
- **Multi-Shot Generation:** Supported in newer Seedance workflows; use timestamped `SHOT 1` / `SHOT 2` hard-cut formatting with `END STATE` locks.
- **Scene-by-Scene Chaining:** Extract `@PREVIOUS_SCENE_LAST_FRAME` from Shot 1 and feed it as the start frame of Shot 2 for seamless 20–60s films.

See also:
- [Character Sheet Prompt Template](../templates/character-sheet-prompt-template.md)
- [Location Prompt Template](../templates/location-prompt-template.md)

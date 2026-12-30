# ML-003: 20-Second Indian City Tour — Cloned Host Across 4 Landmarks

Category: 47. Multi-Location Personalised Videos
Subcategory: Regional & Cultural Multi-Location
Concept ID: ML-003
Target Audience: Indian creators, AIFM students, travel/tech founders, and regional brands
Recommended Platform: Instagram Reels / YouTube Shorts / LinkedIn
Duration: 20 seconds
Difficulty: Intermediate
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`, an Indian creator delivers a 20-second narrative across 4 iconic regional backdrops—a Bengaluru glass tech park, a Mumbai coastal promenade, a Jaipur sandstone courtyard, and a modern Delhi metro station—proving how AI filmmaking lets one solo creator shoot nationwide from home.

## Creative Objective

Showcase culturally grounded multi-location storytelling for Indian creators using cloned likeness and cloned voice.

## Why This Concept Works

Combines regional pride and recognizable Indian visual textures with the high-retention 5-second location-reset rhythm.

## Visual Hook

At `0.00s`, `@PERSON_REFERENCE` stands before a modern Bengaluru glass facade speaking in `@VOICE_REFERENCE`: *"Four cities, one afternoon, zero flights."*

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.
  - `@OUTFIT_REFERENCE` — Crisp white linen shirt with sleeves rolled to mid-forearm and dark navy trousers.
  - `@VOICE_REFERENCE` — Authorized cloned voice.
  - `@LOCATION_REFERENCE` — 4 Indian location plates (Bengaluru Tech Park, Mumbai Promenade, Jaipur Courtyard, Delhi Metro Platform).
  - **Do Not Inherit:** Do not inherit grey studio backdrops or sheet poses from `@PERSON_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16, 24fps natural motion
- 4 shots (`5s + 5s + 5s + 5s = 20s`) at locked 65mm eye-level scale
- Continuous `@VOICE_REFERENCE` audio track

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — 4 Indian location plates (Bengaluru Tech Park, Mumbai Promenade, Jaipur Courtyard, Delhi Metro Platform).)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Crisp white linen shirt with sleeves rolled to mid-forearm and dark navy trousers.)
- **Total Scenes Required:** 4 scene(s) (Scene 1: 0.00–5.00s, Scene 2: 5.00–10.00s, Scene 3: 10.00–15.00s, Scene 4: 15.00–20.00s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (`0.00–5.00s`)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (`5.00–10.00s`)](prompts/scenes/scene-02.md)
  - [Scene 3 Prompt (`10.00–15.00s`)](prompts/scenes/scene-03.md)
  - [Scene 4 Prompt (`15.00–20.00s`)](prompts/scenes/scene-04.md)

## Scene Breakdown

Scene 1 (`0.00–5.00s`):
Duration: 5 seconds.
Description: Bengaluru Glass Tech Park — 65mm eye-level MCU in crisp morning daylight. HARD CUT.

Scene 2 (`5.00–10.00s`):
Duration: 5 seconds.
Description: Mumbai Coastal Promenade — 65mm MCU with sea breeze and warm afternoon sun. HARD CUT.

Scene 3 (`10.00–15.00s`):
Duration: 5 seconds.
Description: Jaipur Sandstone Courtyard — 65mm MCU framed by carved pink sandstone arches in golden light. HARD CUT.

Scene 4 (`15.00–20.00s`):
Duration: 5 seconds.
Description: Modern Delhi Metro Station — 65mm MCU in sleek evening architectural lighting. `END STATE`: Confident smile held through `20.00s`.

## Main Production Prompt

### A. Video Objective
Deliver a 20-second multi-city Indian creator showcase using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`.

### B. Visual Style
Photorealistic contemporary cinema, ARRI Alexa 35 portrait clarity, unified natural skin tones across distinct regional palettes.

### C. Subject Description & Acting Task
One creator (`@PERSON_REFERENCE`) in `@OUTFIT_REFERENCE` (white linen shirt, rolled sleeves).
- **SCENE DIRECTION:** Energized storyteller demonstrating the power of AI filmmaking.
- **MOTIVE:** Inspire Indian creators to think beyond studio walls.
- **GOAL:** Make all 4 cities feel cohesive and physically real.
- **OBSTACLE:** Skepticism about AI location consistency.
- **TACTIC:** Keep posture, lens scale, and conversational cadence steady across every city jump.
- **Gaze & Blink Safety:** Direct engaged eye contact with lens; natural blink cadence.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** `@PERSON_REFERENCE` centered in 65mm chest-up framing across all 4 locations.
- **Prop Continuity:** Identical white linen shirt (rolled sleeves) across all 4 shots.

### E. Cinematography
65mm spherical portrait lens at eye level across all 4 shots. Hard editorial cuts at `5.00s`, `10.00s`, and `15.00s`.

### F. Lighting
Natural location-accurate daylight/twilight with soft frontal fill keeping facial exposure consistent across Bengaluru, Mumbai, Jaipur, and Delhi.

### G. Motion, Physics & Action Timing
- **Physics:** White linen fabric and hair stir gently in Mumbai sea breeze (`Shot 2`); realistic shirt creasing and natural shoulder breathing.
- **0.00–5.00s — BENGALURU:** *"Four cities, one afternoon, zero flights."* HARD CUT.
- **5.00–10.00s — MUMBAI:** *"From coastal promenades..."* HARD CUT.
- **10.00–15.00s — JAIPUR:** *"...to heritage courtyards—using one character sheet and one cloned voice."* HARD CUT.
- **15.00–20.00s — DELHI:** *"Welcome to the new era of Indian AI filmmaking."* `END STATE`: Confident smile through `20.00s`.

### H. Audio
Continuous `@VOICE_REFERENCE` dialogue (`0.2–19.5s`) + subtle regional ambience shifts. No music, no subtitles.

### I. Ending
65mm portrait in sleek evening station lighting, smiling calmly through `20.00s`.

### J. Negative Instructions & Continuity Lock
1. Identical `@PERSON_REFERENCE` face and rolled-sleeve white linen shirt across all 4 cities.
2. Zero studio grey backdrop bleed and zero distorted background signage text.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (4x 5s I2V clips + `@VOICE_REFERENCE` lip-sync)

[4x 5s 65mm eye-level I2V clips anchored on `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE`, excluding studio backdrop] Shot 1: Bengaluru glass tech park. Shot 2: Mumbai coastal promenade with gentle sea breeze. Shot 3: Jaipur pink sandstone courtyard. Shot 4: Modern Delhi metro station at evening, ending on a confident smile. Negative prompt: outfit change, facial morphing, gibberish signs, studio grey backdrop.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (white linen shirt); `@VOICE_REFERENCE` (cloned voice).
[0.00–5.00s — SHOT 1 BENGALURU] 65mm MCU: *"Four cities, one afternoon, zero flights."* HARD CUT.
[5.00–10.00s — SHOT 2 MUMBAI] 65mm MCU by sea promenade: *"From coastal promenades..."* HARD CUT.
[10.00–15.00s — SHOT 3 JAIPUR] 65mm MCU by sandstone arches: *"...to heritage courtyards—using one character sheet and one cloned voice."* HARD CUT.
[15.00–20.00s — SHOT 4 DELHI] 65mm MCU in modern metro station: *"Welcome to the new era of Indian AI filmmaking."* END STATE: Smile through 20.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across 4 sequential 5s 65mm MCU clips: Bengaluru Tech Park -> Mumbai Coast -> Jaipur Courtyard -> Delhi Metro, synced to `@VOICE_REFERENCE`.

## How to Generate

1. **Pre-generation preparation:** Prepare 3-panel `@PERSON_REFERENCE`, 4 location plates (`@LOCATION_REFERENCE`), and 20s `@VOICE_REFERENCE` audio.
2. **Reference images:** Attach `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE` on all 4 shots.
3. **Initial image / last frame:** Keep eye-line height identical across all 4 starting keyframes.
4. **Main action & subject movement:** Keep head turns minimal so face stays crisp.
5. **Camera & lighting control:** Match `65mm` chest-up framing across all 4 cities.
6. **Continuity & iteration:** Keep background signs blurred (`f/2.4`) to avoid gibberish text.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Shallow `f/2.4` DOF keeps city landmarks recognizable while preventing AI sign-text artifacts.

## Recommended Settings

- **Happy Wan:** 4x 5s I2V clips + lip-sync.
- **Seedance:** Multi-shot 20s with `@VOICE_REFERENCE` on 2.5+.
- **Kling:** `Bind Face Subject` + Omni Reference.

## Common Mistakes

- **Prompting readable city billboard text:** Always blur background signage.

## Improvement Tips

- **Pass 2:** Add subtle city name labels (`Bengaluru`, `Mumbai`, `Jaipur`, `Delhi`) in post-production.

## Research References

- Multi-Location Transition Reel Blueprint (Merra AI / VideoDatabase), Research Date: 2026-12-31, Observed technique: 4-location rapid reset with locked chest-up framing; transformed into an original 20s Indian creator tour.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

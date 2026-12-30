# ML-020: 20-Second AI Filmmaker Showcase — Desk to Impossible Worlds

Category: 47. Multi-Location Personalised Videos
Subcategory: AI Filmmaking & Creative Tech
Concept ID: ML-020
Target Audience: AI filmmakers, AIFM students, and creative technologists
Recommended Platform: YouTube Shorts / Instagram Reels / X
Duration: 20 seconds
Difficulty: Intermediate
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`, an AI filmmaker demonstrates the power of virtual production across 4 worlds in 20 seconds—a Cozy Home Desk (`0–5s`), a Red-Rock Desert Canyon (`5–10s`), a Rainy Neon Cyberpunk Alley (`10–15s`), and a Misty Nordic Sea Cliff (`15–20s`).

## Creative Objective

Showcase the exact creative power of the AIFM library by placing one real creator across four cinematic worlds in 20 seconds.

## Why This Concept Works

Jumping from an ordinary bedroom desk straight into a desert canyon, neon alley, and Nordic cliff proves AI filmmaking's magic instantaneously.

## Visual Hook

At `0.00s`, `@PERSON_REFERENCE` sits at an ordinary desk speaking immediately in `@VOICE_REFERENCE`: *"I shot this entire video without leaving my desk."*

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.
  - `@OUTFIT_REFERENCE` — Matte-black field jacket over charcoal tee.
  - `@VOICE_REFERENCE` — Authorized cloned voice.
  - `@LOCATION_REFERENCE` — 4 cinematic worlds (Home Desk, Red-Rock Canyon, Rainy Neon Alley, Misty Sea Cliff).
  - **Do Not Inherit:** Do not inherit grey studio backdrops from `@PERSON_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16, 24fps filmic motion
- 4 shots (`5s + 5s + 5s + 5s = 20s`) at locked 65mm MCU
- Continuous `@VOICE_REFERENCE` track

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — 4 cinematic worlds (Home Desk, Red-Rock Canyon, Rainy Neon Alley, Misty Sea Cliff).)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Matte-black field jacket over charcoal tee.)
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
Description: Ordinary Home Desk — 65mm MCU delivering the hook. HARD CUT.

Scene 2 (`5.00–10.00s`):
Duration: 5 seconds.
Description: Red-Rock Desert Canyon — 65mm MCU in blazing golden sunset rim light. HARD CUT.

Scene 3 (`10.00–15.00s`):
Duration: 5 seconds.
Description: Rainy Neon Cyberpunk Alley — 65mm MCU lit by cyan/magenta neon reflections. HARD CUT.

Scene 4 (`15.00–20.00s`):
Duration: 5 seconds.
Description: Misty Nordic Sea Cliff — 65mm MCU with dramatic ocean mist behind. `END STATE`: Confident creator smile through `20.00s`.

## Main Production Prompt

### A. Video Objective
Demonstrate virtual multi-world AI filmmaking in 20 seconds using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`.

### B. Visual Style
Photorealistic cinema, ARRI Alexa 35 aesthetic, rich location-accurate color grading across 4 contrasting worlds (`#242629` black field jacket anchored throughout).

### C. Subject Description & Acting Task
One AI filmmaker (`@PERSON_REFERENCE`) in `@OUTFIT_REFERENCE` (matte-black field jacket).
- **SCENE DIRECTION:** Excited yet composed director demonstrating a breakthrough workflow.
- **MOTIVE:** Inspire students and creators to build worlds from home.
- **GOAL:** Make every world transition jaw-dropping.
- **OBSTACLE:** Viewers think AI video looks fake or inconsistent.
- **TACTIC:** Keep facial proportions, jacket, and calm delivery 100% locked while worlds explode with atmosphere around them.
- **Gaze & Blink Safety:** Engaged lens contact; natural blink cadence.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** `@PERSON_REFERENCE` centered in 65mm chest-up framing across all 4 worlds.
- **Prop Continuity:** Identical matte-black field jacket and charcoal tee across all 4 shots.

### E. Cinematography
65mm spherical portrait lens across all 4 worlds. Hard cuts at `5.00s`, `10.00s`, and `15.00s`.

### F. Lighting
Warm desk lamp (`3200K`) -> golden desert sunset (`3400K`) -> cyan/magenta neon (`6000K`) -> cool misty sea cliff (`5800K`).

### G. Motion, Physics & Action Timing
- **Physics:** Field jacket collar sits cleanly; desert wind (`Shot 2`) and coastal mist (`Shot 4`) stir hair naturally.
- **0.00–5.00s — HOME DESK:** *"I shot this entire video without leaving my desk."* HARD CUT.
- **5.00–10.00s — DESERT CANYON:** *"No flights to red-rock canyons..."* HARD CUT.
- **10.00–15.00s — NEON ALLEY:** *"...no rain-rigged night shoots..."* HARD CUT.
- **15.00–20.00s — SEA CLIFF:** *"...just one character sheet, one cloned voice, and the right prompts. Link in bio."* `END STATE`: Confident smile through `20.00s`.

### H. Audio
Continuous `@VOICE_REFERENCE` dialogue (`0.3–19.6s`) + subtle atmospheric shifts (quiet room -> desert wind -> rainy alley -> ocean surf). No music, no subtitles.

### I. Ending
65mm misty sea cliff portrait smiling confidently through `20.00s`.

### J. Negative Instructions & Continuity Lock
1. Identical `@PERSON_REFERENCE` face and matte-black field jacket across all 4 worlds.
2. Zero studio grey backdrop bleed and zero plastic CGI skin.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (4x 5s I2V clips + `@VOICE_REFERENCE` lip-sync)

[4x 5s 65mm I2V clips anchored on `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE`, excluding studio backdrop] Shot 1: Ordinary home desk. Shot 2: Red-rock desert canyon at golden sunset. Shot 3: Rainy neon cyberpunk alley with cyan-magenta bokeh. Shot 4: Misty Nordic sea cliff with ocean wind, ending on a confident smile. Negative prompt: outfit change, facial morphing, CGI plastic skin, studio grey backdrop.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (matte-black field jacket); `@VOICE_REFERENCE` (cloned voice).
[0.00–5.00s — SHOT 1 DESK] 65mm MCU: *"I shot this entire video without leaving my desk."* HARD CUT.
[5.00–10.00s — SHOT 2 DESERT] 65mm MCU: *"No flights to red-rock canyons..."* HARD CUT.
[10.00–15.00s — SHOT 3 NEON] 65mm MCU: *"...no rain-rigged night shoots..."* HARD CUT.
[15.00–20.00s — SHOT 4 CLIFF] 65mm MCU: *"...just one character sheet, one cloned voice, and the right prompts. Link in bio."* END STATE: Smile through 20.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across 4 sequential 5s 65mm MCU clips: Home Desk -> Red-Rock Canyon -> Rainy Neon Alley -> Misty Sea Cliff, synced to `@VOICE_REFERENCE`.

## How to Generate

1. **Pre-generation preparation:** Prepare 3-panel `@PERSON_REFERENCE`, 4 world keyframes, and 20s `@VOICE_REFERENCE` audio.
2. **Reference images:** Attach `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE` on all 4 shots.
3. **Initial image / last frame:** Keep eye-line pixel height identical across all 4 keyframes.
4. **Main action & subject movement:** Keep head centered so every world-jump hits cleanly.
5. **Camera & lighting control:** Match 65mm chest-up scale.
6. **Continuity & iteration:** Add kinetic captions in post-production.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Opening at an ordinary desk makes the sudden jump to 3 cinematic worlds 10x more impressive.

## Recommended Settings

- **Happy Wan:** 4x 5s I2V clips + lip-sync.
- **Seedance:** Multi-shot 20s with `@VOICE_REFERENCE` on 2.5+.
- **Kling:** `Bind Face Subject` + Omni Reference.

## Common Mistakes

- **Starting in the desert at 0s:** Loses the "shot from my desk" contrast hook.

## Improvement Tips

- **Pass 2:** Add subtle environment foley (desert wind, neon rain, ocean surf) under `@VOICE_REFERENCE` in post.

## Research References

- Virtual Production & AI Filmmaker Showcase Reels (YouTube / Instagram Reels), Research Date: 2026-12-31, Observed technique: Ordinary desk opener cutting to 3 impossible cinema worlds; transformed into an original 20s AIFM showcase reel.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

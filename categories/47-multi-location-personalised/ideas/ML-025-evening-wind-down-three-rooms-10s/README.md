# ML-025: 10-Second 3-Location Evening Wind-Down Routine

Category: 47. Multi-Location Personalised Videos
Subcategory: Lifestyle & Wellness Routine
Concept ID: ML-025
Target Audience: Sleep/wellness creators, mindfulness apps, and lifestyle brands
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts
Duration: 10 seconds
Difficulty: Beginner
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`, a creator shares a calm 10-second evening wind-down habit across 3 cozy home spaces—Closing Laptop at Desk (`0–3.5s`), Warm Lamp-Lit Sofa (`3.5–7s`), and Quiet Starlit Balcony (`7–10s`).

## Creative Objective

Evoke tranquil evening decompression in 10 seconds using cloned likeness and cloned voice.

## Why This Concept Works

Stepping through three progressively calmer lighting temperatures (`4800K` desk -> `2900K` sofa -> `2700K` night balcony) creates an immediate sensory exhale.

## Visual Hook

At `0.00s`, `@PERSON_REFERENCE` sits at a desk in fading evening light speaking softly in `@VOICE_REFERENCE`: *"Closing the laptop at seven..."*

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.
  - `@OUTFIT_REFERENCE` — Soft oatmeal knit cardigan over cream tee.
  - `@VOICE_REFERENCE` — Authorized cloned voice.
  - `@LOCATION_REFERENCE` — 3 evening home spaces (Desk, Lamp-Lit Sofa, Night Balcony).
  - **Do Not Inherit:** Do not inherit grey studio backdrops from `@PERSON_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16, 24fps serene motion
- 3 shots (`3.5s + 3.5s + 3.0s = 10s`) at locked 65mm MCU
- Continuous soft `@VOICE_REFERENCE` track

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — 3 evening home spaces (Desk, Lamp-Lit Sofa, Night Balcony).)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Soft oatmeal knit cardigan over cream tee.)
- **Total Scenes Required:** 3 scene(s) (Scene 1: 0.00–3.50s, Scene 2: 3.50–7.00s, Scene 3: 7.00–10.00s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (`0.00–3.50s`)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (`3.50–7.00s`)](prompts/scenes/scene-02.md)
  - [Scene 3 Prompt (`7.00–10.00s`)](prompts/scenes/scene-03.md)

## Scene Breakdown

Scene 1 (`0.00–3.50s`):
Duration: 3.5 seconds.
Description: Evening Desk — 65mm MCU in fading dusk light. HARD CUT.

Scene 2 (`3.50–7.00s`):
Duration: 3.5 seconds.
Description: Lamp-Lit Sofa — 65mm MCU in warm `2900K` living room glow. HARD CUT.

Scene 3 (`7.00–10.00s`):
Duration: 3 seconds.
Description: Quiet Night Balcony — 65mm MCU with warm string lights behind, calm exhale. `END STATE`: Peaceful smile through `10.00s`.

## Main Production Prompt

### A. Video Objective
Deliver a calming 10-second evening wind-down reel using `@PERSON_REFERENCE` and `@VOICE_REFERENCE` across 3 home spaces.

### B. Visual Style
Photorealistic slow-living cinema, ARRI Alexa 35 aesthetic. Palette: oatmeal knit (`#E3DCD0`), warm `2800K` lamp amber (`#E09C48`), and deep evening slate (`#1D242B`).

### C. Subject Description & Acting Task
One creator (`@PERSON_REFERENCE`) in `@OUTFIT_REFERENCE` (oatmeal knit cardigan).
- **SCENE DIRECTION:** Unhurried, deeply relaxed end-of-day calm.
- **MOTIVE:** Encourage healthy evening screen boundaries.
- **GOAL:** Leave the viewer feeling calmer in 10 seconds.
- **OBSTACLE:** Fast hectic social feeds.
- **TACTIC:** Speak softly and unhurriedly with a gentle exhale on the final shot.
- **Gaze & Blink Safety:** Soft engaged lens contact; relaxed natural blink cadence.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** `@PERSON_REFERENCE` centered in 65mm chest-up framing across all 3 rooms.
- **Prop Continuity:** Exact same oatmeal knit cardigan and cream tee across all 3 shots.

### E. Cinematography
65mm portrait lens at eye level across all 3 spaces. Hard cuts at `3.50s` and `7.00s`.

### F. Lighting
Fading `4800K` desk dusk -> cozy `2900K` sofa lamp -> warm `2700K` balcony string-light bokeh.

### G. Motion, Physics & Action Timing
- **Physics:** Soft oatmeal knit cardigan drapes comfortably; gentle evening breeze stirs hair slightly on the balcony.
- **0.00–3.50s — DESK:** *"Closing the laptop at seven..."* HARD CUT.
- **3.50–7.00s — SOFA:** *"...trading screens for quiet lamp light..."* HARD CUT.
- **7.00–10.00s — BALCONY:** *"...changed my sleep completely. Goodnight."* `END STATE`: Peaceful smile through `10.00s`.

### H. Audio
Soft, intimate `@VOICE_REFERENCE` dialogue (`0.3–9.5s`) + quiet evening room stillness. No music, no subtitles.

### I. Ending
65mm night balcony portrait smiling peacefully with warm string-light bokeh behind through `10.00s`.

### J. Negative Instructions & Continuity Lock
1. Identical `@PERSON_REFERENCE` face and oatmeal cardigan across all 3 spaces.
2. Zero studio grey backdrop bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (3 short I2V clips + `@VOICE_REFERENCE` lip-sync)

[3 short 65mm I2V clips anchored on `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE`, excluding studio backdrop] Shot 1 (0–3.5s): Evening desk MCU in fading dusk light. Shot 2 (3.5–7s): Cozy sofa MCU in warm `2900K` lamp light. Shot 3 (7–10s): Quiet night balcony MCU with warm string-light bokeh behind, ending on a peaceful smile. Negative prompt: outfit change, facial morphing, harsh bright lighting, studio grey backdrop.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (oatmeal knit cardigan); `@VOICE_REFERENCE` (cloned voice).
[0.00–3.50s — SHOT 1 DESK] 65mm MCU: *"Closing the laptop at seven..."* HARD CUT.
[3.50–7.00s — SHOT 2 SOFA] 65mm MCU in `2900K` lamp light: *"...trading screens for quiet lamp light..."* HARD CUT.
[7.00–10.00s — SHOT 3 BALCONY] 65mm MCU with warm string-light bokeh: *"...changed my sleep completely. Goodnight."* END STATE: Smile through 10.00s.
AUDIO: Soft intimate `@VOICE_REFERENCE`. No music, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across 3 sequential 65mm MCU clips: Evening Desk (`0–3.5s`) -> Cozy Sofa (`3.5–7s`) -> Night Balcony (`7–10s`), synced to `@VOICE_REFERENCE`.

## How to Generate

1. **Pre-generation preparation:** Prepare 3-panel `@PERSON_REFERENCE`, 3 evening home keyframes, and 10s `@VOICE_REFERENCE` audio.
2. **Reference images:** Attach `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE` on all 3 shots.
3. **Initial image / last frame:** Keep eye-line pixel height identical across all 3 keyframes.
4. **Main action & subject movement:** Keep delivery soft, unhurried, and intimate.
5. **Camera & lighting control:** Step down color temperature (`4800K -> 2900K -> 2700K`) across cuts.
6. **Continuity & iteration:** Add soft minimal captions in post-production.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Stepping down lighting warmth across 3 home rooms creates an immediate emotional wind-down even on silent autoplay.

## Recommended Settings

- **Happy Wan:** 3 short I2V clips + lip-sync.
- **Seedance:** Multi-shot 10s with `@VOICE_REFERENCE` on 2.5+.
- **Kling:** `Bind Face Subject` + Omni Reference.

## Common Mistakes

- **Using bright harsh studio lighting in Shot 2/3:** Breaks the cozy evening sleep mood.

## Improvement Tips

- **Pass 2:** Add a gentle quiet exhale at `9.20s` right before the smile holds.

## Research References

- Slow-Living Evening Routine Reels (Pinterest / Instagram Reels), Research Date: 2026-12-31, Observed technique: 3-room warm lighting step-down in 10s; transformed into an original personalised wind-down reel.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

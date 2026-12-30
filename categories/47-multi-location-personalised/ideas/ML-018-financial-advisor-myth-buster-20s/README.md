# ML-018: 20-Second Financial Advisor — Everyday Money Myth-Buster

Category: 47. Multi-Location Personalised Videos
Subcategory: Finance & Consulting Authority
Concept ID: ML-018
Target Audience: Financial advisors, fintech creators, and B2B consultants
Recommended Platform: Instagram Reels / YouTube Shorts / LinkedIn
Duration: 20 seconds
Difficulty: Intermediate
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`, a financial advisor busts a common money myth across 4 relatable everyday locations in 20 seconds—Outside a Glass Bank Tower (`0–5s`), a Grocery Store Aisle (`5–10s`), a Coffee Shop (`10–15s`), and a Calm Home Desk (`15–20s`).

## Creative Objective

Make personal finance relatable and authoritative in 20 seconds using cloned likeness and cloned voice.

## Why This Concept Works

Teaching finance inside everyday spending locations (`grocery aisle`, `coffee shop`) breaks the "boring suit in an office" stereotype and boosts retention.

## Visual Hook

At `0.00s`, `@PERSON_REFERENCE` stands outside a glass financial tower speaking immediately in `@VOICE_REFERENCE`: *"Skipping your morning coffee won't make you rich."*

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.
  - `@OUTFIT_REFERENCE` — Smart-casual slate-blue button-down shirt (no tie).
  - `@VOICE_REFERENCE` — Authorized cloned voice.
  - `@LOCATION_REFERENCE` — 4 everyday spaces (Glass Financial Building, Grocery Aisle, Coffee Shop, Home Desk).
  - **Do Not Inherit:** Do not inherit grey studio backdrops from `@PERSON_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16, 24fps natural motion
- 4 shots (`5s + 5s + 5s + 5s = 20s`) at locked 65mm MCU
- Continuous `@VOICE_REFERENCE` track

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — 4 everyday spaces (Glass Financial Building, Grocery Aisle, Coffee Shop, Home Desk).)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Smart-casual slate-blue button-down shirt (no tie).)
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
Description: Glass Financial Tower — 65mm MCU delivering contrarian money hook. HARD CUT.

Scene 2 (`5.00–10.00s`):
Duration: 5 seconds.
Description: Grocery Store Aisle — 65mm MCU walking calmly past blurred shelves. HARD CUT.

Scene 3 (`10.00–15.00s`):
Duration: 5 seconds.
Description: Coffee Shop — 65mm MCU seated casually. HARD CUT.

Scene 4 (`15.00–20.00s`):
Duration: 5 seconds.
Description: Calm Home Desk — 65mm MCU delivering closing wealth rule. `END STATE`: Assured nod through `20.00s`.

## Main Production Prompt

### A. Video Objective
Deliver a high-retention 20-second personal finance myth-buster using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`.

### B. Visual Style
Photorealistic modern advisory cinema, ARRI Alexa 35 aesthetic. Palette: slate-blue shirt (`#3D5266`), crisp urban glass (`#7E94A6`), and warm home walnut (`#6B4B30`).

### C. Subject Description & Acting Task
One advisor (`@PERSON_REFERENCE`) in `@OUTFIT_REFERENCE` (slate-blue button-down).
- **SCENE DIRECTION:** Sharp, approachable friend cutting through bad internet money advice.
- **MOTIVE:** Help young professionals focus on high-leverage financial habits.
- **GOAL:** Land one clear takeaway in 20 seconds.
- **OBSTACLE:** Finance content feels intimidating or preachy.
- **TACTIC:** Speak conversationally with a slight knowing smile across everyday locations.
- **Gaze & Blink Safety:** Engaged lens contact; natural blink cadence.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** `@PERSON_REFERENCE` centered in 65mm chest-up framing across all 4 locations.
- **Prop Continuity:** Identical slate-blue button-down shirt across all 4 shots; background grocery labels softly blurred (`f/2.4`) to avoid text clutter.

### E. Cinematography
65mm portrait lens at eye level across all 4 shots. Hard cuts at `5.00s`, `10.00s`, and `15.00s`.

### F. Lighting
Crisp daylight (`5200K`) -> bright store (`4800K`) -> warm cafe (`3600K`) -> soft desk lamp (`3200K`).

### G. Motion, Physics & Action Timing
- **Physics:** Cotton shirt creases naturally with breathing and Shot 2 aisle walk.
- **0.00–5.00s — BANK TOWER:** *"Skipping your morning coffee won't make you rich."* HARD CUT.
- **5.00–10.00s — GROCERY AISLE:** *"Micro-guilt never built wealth—automated investing..."* HARD CUT.
- **10.00–15.00s — COFFEE SHOP:** *"...and growing your primary income did."* HARD CUT.
- **15.00–20.00s — HOME DESK:** *"Follow for the exact three-account setup."* `END STATE`: Assured smile through `20.00s`.

### H. Audio
Continuous `@VOICE_REFERENCE` dialogue (`0.3–19.4s`) + subtle room tone shifts. No music, no subtitles.

### I. Ending
65mm home desk portrait smiling calmly through `20.00s`.

### J. Negative Instructions & Continuity Lock
1. Identical `@PERSON_REFERENCE` face and slate-blue shirt across all 4 locations.
2. Blurred background shelves in Shot 2 (zero gibberish grocery text) and zero studio grey backdrop bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (4x 5s I2V clips + `@VOICE_REFERENCE` lip-sync)

[4x 5s 65mm I2V clips anchored on `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE`, excluding studio backdrop] Shot 1: Outside glass financial building. Shot 2: Softly blurred grocery store aisle walk. Shot 3: Warm coffee shop. Shot 4: Calm home desk, ending on an assured nod. Negative prompt: outfit change, gibberish grocery labels, facial morphing, studio grey backdrop.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (slate-blue button-down); `@VOICE_REFERENCE` (cloned voice).
[0.00–5.00s — SHOT 1 TOWER] 65mm MCU: *"Skipping your morning coffee won't make you rich."* HARD CUT.
[5.00–10.00s — SHOT 2 GROCERY] 65mm MCU walk: *"Micro-guilt never built wealth—automated investing..."* HARD CUT.
[10.00–15.00s — SHOT 3 CAFE] 65mm MCU: *"...and growing your primary income did."* HARD CUT.
[15.00–20.00s — SHOT 4 DESK] 65mm MCU: *"Follow for the exact three-account setup."* END STATE: Smile through 20.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across 4 sequential 5s 65mm MCU clips: Glass Tower -> Grocery Aisle -> Coffee Shop -> Home Desk, synced to `@VOICE_REFERENCE`.

## How to Generate

1. **Pre-generation preparation:** Prepare 3-panel `@PERSON_REFERENCE`, 4 location plates, and 20s `@VOICE_REFERENCE` audio.
2. **Reference images:** Attach `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE` on all 4 shots.
3. **Initial image / last frame:** Keep eye-line height identical across all 4 keyframes.
4. **Main action & subject movement:** Keep delivery conversational and relaxed.
5. **Camera & lighting control:** Keep Shot 2 grocery shelves softly out of focus (`f/2.4`) so no text warps.
6. **Continuity & iteration:** Add kinetic captions in post-production.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Contrarian hook (`"Skipping coffee won't make you rich"`) + everyday locations maximizes finance-niche retention.

## Recommended Settings

- **Happy Wan:** 4x 5s I2V clips + lip-sync.
- **Seedance:** Multi-shot 20s with `@VOICE_REFERENCE` on 2.5+.
- **Kling:** `Bind Face Subject` + Omni Reference.

## Common Mistakes

- **Prompting crisp-focused supermarket price tags behind the speaker:** Causes distracting AI text gibberish.

## Improvement Tips

- **Pass 2:** Add bold highlighted captions on *"automated investing"* in post-production.

## Research References

- Everyday-Location Finance Myth-Buster Reels (Instagram Reels / Adverra Studio), Research Date: 2026-12-31, Observed technique: Contrarian financial hook across 4 everyday spending spots; transformed into an original 20s advisor reel.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# ML-021: 10-Second 3-Location Hydration Bottle Promo

Category: 47. Multi-Location Personalised Videos
Subcategory: Multi-Location Product Promotion
Concept ID: ML-021
Target Audience: Hydration D2C brands, fitness creators, and affiliate marketers
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts
Duration: 10 seconds
Difficulty: Beginner
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Using `@PERSON_REFERENCE`, `@PRODUCT_REFERENCE` (matte-sage insulated bottle), and `@VOICE_REFERENCE`, a creator promotes all-day hydration across 3 daily stops in 10 seconds—Morning Gym (`0–3.5s`), Parked Car (`3.5–7s`), and Sunlit Office Desk (`7–10s`).

## Creative Objective

Prove "stays ice-cold from gym to office" in 10 fast seconds using cloned likeness and cloned voice.

## Why This Concept Works

Rapid 3.5s transitions across three real daily stops make all-day insulation tangible.

## Visual Hook

At `0.00s`, `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` in a sunlit gym speaking immediately in `@VOICE_REFERENCE`.

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.
  - `@OUTFIT_REFERENCE` — Crisp black athletic tee.
  - `@PRODUCT_REFERENCE` — Matte-sage insulated stainless water bottle.
  - `@VOICE_REFERENCE` — Authorized cloned voice.
  - **Do Not Inherit:** Do not inherit grey studio backdrops from `@PERSON_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16, 24fps natural motion
- 3 shots (`3.5s + 3.5s + 3.0s = 10s`) at 50mm eye-level MCU
- Continuous `@VOICE_REFERENCE` track

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — controlled production set)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-sage insulated stainless water bottle.); `@OUTFIT_REFERENCE` (Crisp black athletic tee.)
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
Description: Morning Gym — 50mm MCU holding `@PRODUCT_REFERENCE` at chest height. HARD CUT.

Scene 2 (`3.50–7.00s`):
Duration: 3.5 seconds.
Description: Parked Car — 50mm MCU holding `@PRODUCT_REFERENCE` in natural side-window light. HARD CUT.

Scene 3 (`7.00–10.00s`):
Duration: 3 seconds.
Description: Sunlit Office Desk — 50mm MCU smiling beside `@PRODUCT_REFERENCE` for CTA. `END STATE`: Warm smile through `10.00s`.

## Main Production Prompt

### A. Video Objective
Promote an insulated water bottle across 3 daily stops in 10 seconds using `@PERSON_REFERENCE`, `@PRODUCT_REFERENCE`, and `@VOICE_REFERENCE`.

### B. Visual Style
Photorealistic organic creator reel, crisp natural daylight across all 3 stops.

### C. Subject Description & Acting Task
One creator (`@PERSON_REFERENCE`) in `@OUTFIT_REFERENCE` (black athletic tee) holding `@PRODUCT_REFERENCE`.
- **SCENE DIRECTION:** Upbeat, genuine daily-carry endorsement.
- **MOTIVE:** Show 12-hour cold retention in real life.
- **GOAL:** Keep product and face consistent across all 3 cuts.
- **OBSTACLE:** Fast 10s pacing.
- **TACTIC:** Hold bottle steadily in right hand at chest height across every cut.
- **Gaze & Blink Safety:** Natural lens engagement and blink cadence.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** `@PERSON_REFERENCE` centered in 50mm chest-up framing; `@PRODUCT_REFERENCE` held steadily in right hand.
- **Prop Continuity:** Exact same matte-sage bottle and black tee across all 3 shots.

### E. Cinematography
50mm eye-level MCU locked across all 3 stops. Hard cuts at `3.50s` and `7.00s`.

### F. Lighting
Bright gym daylight (`5000K`) -> car window light (`5400K`) -> sunlit office (`4800K`).

### G. Motion, Physics & Action Timing
- **Physics:** Rigid `@PRODUCT_REFERENCE` bottle held with natural 5-finger grip.
- **0.00–3.50s — GYM:** *"Filled with ice before my 7 AM workout..."* HARD CUT.
- **3.50–7.00s — CAR:** *"...survived two hours in a hot car..."* HARD CUT.
- **7.00–10.00s — OFFICE:** *"...and still ice-cold at my desk. Link below."* `END STATE`: Confident smile through `10.00s`.

### H. Audio
Continuous `@VOICE_REFERENCE` dialogue (`0.2–9.6s`) + subtle room tone. No music, no subtitles.

### I. Ending
50mm sunlit office portrait smiling beside `@PRODUCT_REFERENCE` through `10.00s`.

### J. Negative Instructions & Continuity Lock
1. Identical `@PERSON_REFERENCE`, `@OUTFIT_REFERENCE`, and `@PRODUCT_REFERENCE` across all 3 stops.
2. Natural 5-finger grip; zero studio grey backdrop bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (3 short I2V clips + `@VOICE_REFERENCE` lip-sync)

[3 short 50mm I2V clips anchored on `@PERSON_REFERENCE` + `@PRODUCT_REFERENCE`, excluding studio backdrop] Shot 1 (0–3.5s): Bright gym MCU holding matte-sage bottle. Shot 2 (3.5–7s): Parked car MCU holding same bottle. Shot 3 (7–10s): Sunlit office desk MCU smiling beside same bottle. Negative prompt: warped bottle, deformed fingers, outfit change, studio grey backdrop.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (black athletic tee); `@PRODUCT_REFERENCE` (matte-sage bottle); `@VOICE_REFERENCE` (cloned voice).
[0.00–3.50s — SHOT 1 GYM] 50mm MCU holding `@PRODUCT_REFERENCE`: *"Filled with ice before my 7 AM workout..."* HARD CUT.
[3.50–7.00s — SHOT 2 CAR] 50mm MCU: *"...survived two hours in a hot car..."* HARD CUT.
[7.00–10.00s — SHOT 3 OFFICE] 50mm MCU: *"...and still ice-cold at my desk. Link below."* END STATE: Smile through 10.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`), `@OUTFIT_REFERENCE`, and `@PRODUCT_REFERENCE` (Omni Reference) across 3 sequential 50mm MCU clips: Gym (`0–3.5s`) -> Car (`3.5–7s`) -> Office Desk (`7–10s`), synced to `@VOICE_REFERENCE`.

## How to Generate

1. **Pre-generation preparation:** Prepare 3-panel `@PERSON_REFERENCE`, `@PRODUCT_REFERENCE`, and 10s `@VOICE_REFERENCE` audio.
2. **Reference images:** Attach all 3 references on every shot.
3. **Initial image / last frame:** Keep bottle hand position identical across all 3 keyframes.
4. **Main action & subject movement:** Keep bottle steady so silhouette stays crisp.
5. **Camera & lighting control:** Match 50mm chest-up scale.
6. **Continuity & iteration:** Add kinetic captions in post-production.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Linking 3 real-world heat/time checkpoints proves thermal retention without charts.

## Recommended Settings

- **Happy Wan:** 3 short I2V clips + lip-sync.
- **Seedance:** Multi-shot 10s with `@VOICE_REFERENCE` on 2.5+.
- **Kling:** `Bind Face Subject` + Omni Reference.

## Common Mistakes

- **Changing bottle color or lid style between shots:** Always lock `@PRODUCT_REFERENCE` via Omni Reference / I2V.

## Improvement Tips

- **Pass 2:** Add *"24h Cold"* bold text badge in post-production.

## Research References

- All-Day Carry 3-Stop UGC (Sovran.ai / Adverra Studio), Research Date: 2026-12-31, Observed technique: Gym -> Car -> Office 10s thermal proof; transformed into an original personalised bottle spot.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# ML-002: 10-Second 3-Location Rapid Product Promo (Cloned Likeness + Voice)

Category: 47. Multi-Location Personalised Videos
Subcategory: Multi-Location Product Promotion
Concept ID: ML-002
Target Audience: Solopreneurs, D2C founders, and affiliate creators
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts
Duration: 10 seconds
Difficulty: Beginner
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Using `@PERSON_REFERENCE`, `@PRODUCT_REFERENCE`, and `@VOICE_REFERENCE`, you promote one everyday product across 3 locations in 10 seconds—Morning Kitchen (`0–3.5s`), Car Driver Seat (`3.5–7s`), and Studio Desk (`7–10s`)—proving "goes everywhere with me" utility visually.

## Creative Objective

Demonstrate all-day product versatility in 10 seconds using your cloned image and cloned voice across 3 realistic environments.

## Why This Concept Works

Instead of *telling* viewers a product fits their whole day, showing the same person holding `@PRODUCT_REFERENCE` across 3 locations in 10 seconds proves portability and builds immediate retention.

## Visual Hook

At `0.00s`, `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` in a sunlit kitchen speaking immediately: *"I didn't realise how much I needed this..."*

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.
  - `@OUTFIT_REFERENCE` — Clean olive crew tee.
  - `@PRODUCT_REFERENCE` — Your product (e.g., insulated bottle, pocket charger, or skincare mist).
  - `@VOICE_REFERENCE` — Authorized cloned voice.
  - **Do Not Inherit:** Do not inherit grey studio backdrops or sheet poses from `@PERSON_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16, 24fps natural motion
- 3 rapid shots (`3.5s + 3.5s + 3.0s = 10s`)
- Continuous `@VOICE_REFERENCE` track (20–24 words max)

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — controlled production set)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Your product (e.g., insulated bottle, pocket charger, or skincare mist).); `@OUTFIT_REFERENCE` (Clean olive crew tee.)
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
Description: Morning Kitchen — 50mm eye-level MCU holding `@PRODUCT_REFERENCE` cleanly at chest height. `END STATE`: Natural glance toward product. HARD CUT.

Scene 2 (`3.50–7.00s`):
Duration: 3.5 seconds.
Description: Parked Car Interior — 50mm eye-level MCU in natural side-window light with `@PRODUCT_REFERENCE` visible in hand/cupholder. `END STATE`: Slight nod. HARD CUT.

Scene 3 (`7.00–10.00s`):
Duration: 3 seconds.
Description: Studio Desk — 50mm MCU raising `@PRODUCT_REFERENCE` slightly for the CTA. `END STATE`: Warm smile held through `10.00s`.

## Main Production Prompt

### A. Video Objective
Promote a portable product across 3 daily locations in 10 seconds using `@PERSON_REFERENCE`, `@PRODUCT_REFERENCE`, and `@VOICE_REFERENCE`.

### B. Visual Style
Photorealistic organic creator reel, natural daylight across all 3 interiors, crisp product visibility.

### C. Subject Description & Acting Task
One creator (`@PERSON_REFERENCE`) in `@OUTFIT_REFERENCE` holding `@PRODUCT_REFERENCE`.
- **SCENE DIRECTION:** Casual, genuine daily-carry endorsement.
- **MOTIVE:** Show how seamlessly the product fits morning-to-evening life.
- **GOAL:** Make portability undeniable in 10 seconds.
- **OBSTACLE:** Viewers skip repetitive single-room ads.
- **TACTIC:** Keep framing and product hand-position consistent so only the world behind changes.
- **Gaze & Blink Safety:** Natural lens engagement and blink cadence across all 3 shots.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** `@PERSON_REFERENCE` centered in 50mm chest-up framing; `@PRODUCT_REFERENCE` held steadily in right hand with front label facing lens.
- **Prop Continuity:** Exact same `@PRODUCT_REFERENCE` and olive crew tee across all 3 locations.

### E. Cinematography
50mm eye-level MCU locked across all 3 locations. Hard cuts at `3.50s` and `7.00s`.

### F. Lighting
Natural window daylight (`5200K`) in Kitchen, soft side-window car daylight (`5600K`), and warm desk lamp + window (`4500K`) at Desk.

### G. Motion, Physics & Action Timing
- **Physics:** Rigid `@PRODUCT_REFERENCE` geometry with natural 5-finger grip; realistic cotton tee creases.
- **0.00–3.50s — KITCHEN:** *"I didn't think I'd use this every day..."* HARD CUT.
- **3.50–7.00s — PARKED CAR:** *"...but it literally comes from my kitchen to my commute..."* HARD CUT.
- **7.00–10.00s — STUDIO DESK:** *"...right to my desk. Link below to grab yours."* `END STATE`: Warm smile through `10.00s`.

### H. Audio
Continuous `@VOICE_REFERENCE` dialogue (`0.2–9.7s`) + subtle location room tone. No music, no subtitles.

### I. Ending
50mm MCU at studio desk smiling beside `@PRODUCT_REFERENCE`, held steady through `10.00s`.

### J. Negative Instructions & Continuity Lock
1. Identical `@PERSON_REFERENCE`, `@OUTFIT_REFERENCE`, and `@PRODUCT_REFERENCE` across all 3 locations.
2. Zero warped product label, zero extra fingers, zero studio grey backdrop bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (3 short I2V clips + continuous `@VOICE_REFERENCE` lip-sync)

[3 short 50mm I2V clips anchored on `@PERSON_REFERENCE` + `@PRODUCT_REFERENCE`, excluding studio backdrop] Shot 1 (0–3.5s): Sunlit kitchen MCU holding `@PRODUCT_REFERENCE`. Shot 2 (3.5–7s): Parked car interior MCU holding `@PRODUCT_REFERENCE`. Shot 3 (7–10s): Studio desk MCU smiling beside `@PRODUCT_REFERENCE`. Negative prompt: warped product, deformed hands, outfit change, studio grey backdrop.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (olive crew tee); `@PRODUCT_REFERENCE`; `@VOICE_REFERENCE` (cloned voice).
[0.00–3.50s — SHOT 1 KITCHEN] 50mm MCU holding `@PRODUCT_REFERENCE`: *"I didn't think I'd use this every day..."* HARD CUT.
[3.50–7.00s — SHOT 2 CAR] 50mm MCU in parked car: *"...but it literally comes from my kitchen to my commute..."* HARD CUT.
[7.00–10.00s — SHOT 3 DESK] 50mm MCU at studio desk: *"...right to my desk. Link below to grab yours."* END STATE: Smile through 10.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`), `@OUTFIT_REFERENCE`, and `@PRODUCT_REFERENCE` (Omni Reference) across 3 sequential 50mm MCU clips: Kitchen (`0–3.5s`) -> Parked Car (`3.5–7s`) -> Studio Desk (`7–10s`), synced to `@VOICE_REFERENCE`.

## How to Generate

1. **Pre-generation preparation:** Prepare 3-panel `@PERSON_REFERENCE`, `@PRODUCT_REFERENCE`, and 10s `@VOICE_REFERENCE` audio.
2. **Reference images:** Attach all 3 references on every shot.
3. **Initial image / last frame:** Build 3 aligned 50mm keyframes (Kitchen, Car, Desk).
4. **Main action & subject movement:** Keep `@PRODUCT_REFERENCE` steady in right hand.
5. **Camera & lighting control:** Match 50mm chest-up framing across all 3 shots.
6. **Continuity & iteration:** Add kinetic captions in post-production.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Showing 3 real-world locations in 10s proves everyday utility faster than any spoken adjective.

## Recommended Settings

- **Happy Wan:** 3 short I2V clips + lip-sync.
- **Seedance:** Multi-shot 10s with `@VOICE_REFERENCE` on 2.5+.
- **Kling:** `Bind Face Subject` + Omni Reference.

## Common Mistakes

- **Changing outfit or product angle wildly:** Makes the 3.5s cuts feel disconnected.

## Improvement Tips

- **Pass 2:** Add subtle whoosh SFX at `3.50s` and `7.00s` in post.

## Research References

- Rapid Multi-Location Product Demo Pattern (VideoDatabase / Adverra Studio), Research Date: 2026-12-31, Observed technique: 3-location 10s portability proof; transformed into an original personalised product promo.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

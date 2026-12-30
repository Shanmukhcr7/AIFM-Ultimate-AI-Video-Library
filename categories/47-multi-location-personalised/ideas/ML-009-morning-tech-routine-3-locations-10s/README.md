# ML-009: 10-Second 3-Location Morning Tech Product Routine

Category: 47. Multi-Location Personalised Videos
Subcategory: Multi-Location Product Promotion
Concept ID: ML-009
Target Audience: Tech creators, D2C gadget brands, and affiliate marketers
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts
Duration: 10 seconds
Difficulty: Beginner
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Using `@PERSON_REFERENCE`, `@PRODUCT_REFERENCE` (compact wireless earbuds case), and `@VOICE_REFERENCE`, a creator moves through 3 morning locations in 10 seconds—Bedroom Nightstand (`0–3.5s`), Kitchen Counter (`3.5–7s`), and Sunlit Studio Desk (`7–10s`)—showing seamless all-morning carry.

## Creative Objective

Demonstrate compact everyday portability of a tech product in 10 seconds using cloned likeness and cloned voice.

## Why This Concept Works

Rapid 3.5s location hops prove "always in my pocket" utility visually without sounding like a scripted ad.

## Visual Hook

At `0.00s`, `@PERSON_REFERENCE` picks up `@PRODUCT_REFERENCE` from a sunlit nightstand speaking immediately in `@VOICE_REFERENCE`.

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.
  - `@OUTFIT_REFERENCE` — Clean slate-grey crew tee.
  - `@PRODUCT_REFERENCE` — Matte-black wireless earbuds charging case.
  - `@VOICE_REFERENCE` — Authorized cloned voice.
  - **Do Not Inherit:** Do not inherit grey studio backdrops from `@PERSON_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16, 24fps natural motion
- 3 shots (`3.5s + 3.5s + 3.0s = 10s`) at 50mm eye-level MCU
- Continuous `@VOICE_REFERENCE` track

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — controlled production set)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-black wireless earbuds charging case.); `@OUTFIT_REFERENCE` (Clean slate-grey crew tee.)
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
Description: Bedroom Morning — 50mm MCU holding `@PRODUCT_REFERENCE` neatly at chest height. HARD CUT.

Scene 2 (`3.50–7.00s`):
Duration: 3.5 seconds.
Description: Kitchen Counter — 50mm MCU beside coffee mug holding `@PRODUCT_REFERENCE`. HARD CUT.

Scene 3 (`7.00–10.00s`):
Duration: 3 seconds.
Description: Studio Desk — 50mm MCU smiling calmly with `@PRODUCT_REFERENCE` for CTA. `END STATE`: Warm smile through `10.00s`.

## Main Production Prompt

### A. Video Objective
Promote a pocket-sized tech accessory across 3 morning locations in 10 seconds using `@PERSON_REFERENCE`, `@PRODUCT_REFERENCE`, and `@VOICE_REFERENCE`.

### B. Visual Style
Photorealistic organic creator reel, warm morning daylight across all 3 interiors.

### C. Subject Description & Acting Task
One creator (`@PERSON_REFERENCE`) in `@OUTFIT_REFERENCE` (slate-grey tee) holding `@PRODUCT_REFERENCE`.
- **SCENE DIRECTION:** Casual, authentic morning recommendation.
- **MOTIVE:** Share a daily essential that never leaves their side.
- **GOAL:** Keep product and face crystal clear across all 3 cuts.
- **OBSTACLE:** Fast 10s pacing.
- **TACTIC:** Hold product steadily in right hand at chest height across all 3 rooms.
- **Gaze & Blink Safety:** Natural lens contact and blink cadence.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** `@PERSON_REFERENCE` centered in 50mm chest-up framing; `@PRODUCT_REFERENCE` held steadily in right hand.
- **Prop Continuity:** Exact same matte-black earbuds case and slate-grey tee across all 3 rooms.

### E. Cinematography
50mm eye-level MCU locked across all 3 rooms. Hard cuts at `3.50s` and `7.00s`.

### F. Lighting
Consistent bright morning window light (`5000K`) from camera-left across Bedroom, Kitchen, and Studio Desk.

### G. Motion, Physics & Action Timing
- **Physics:** Rigid `@PRODUCT_REFERENCE` case with natural 5-finger grip; subtle tee creases.
- **0.00–3.50s — BEDROOM:** *"First thing I grab at 7 AM..."* HARD CUT.
- **3.50–7.00s — KITCHEN:** *"...never leaves my side through coffee..."* HARD CUT.
- **7.00–10.00s — DESK:** *"...or deep work. Link below."* `END STATE`: Warm smile through `10.00s`.

### H. Audio
Continuous `@VOICE_REFERENCE` dialogue (`0.2–9.6s`) + subtle room tone. No music, no subtitles.

### I. Ending
50mm MCU at studio desk smiling calmly beside `@PRODUCT_REFERENCE` through `10.00s`.

### J. Negative Instructions & Continuity Lock
1. Identical `@PERSON_REFERENCE`, `@OUTFIT_REFERENCE`, and `@PRODUCT_REFERENCE` across all 3 rooms.
2. Natural 5-finger grip; zero studio grey backdrop bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (3 short I2V clips + `@VOICE_REFERENCE` lip-sync)

[3 short 50mm I2V clips anchored on `@PERSON_REFERENCE` + `@PRODUCT_REFERENCE`, excluding studio backdrop] Shot 1 (0–3.5s): Sunlit bedroom MCU holding `@PRODUCT_REFERENCE`. Shot 2 (3.5–7s): Kitchen counter MCU holding `@PRODUCT_REFERENCE`. Shot 3 (7–10s): Studio desk MCU smiling beside `@PRODUCT_REFERENCE`. Negative prompt: warped case, deformed fingers, outfit change, studio grey backdrop.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (slate-grey tee); `@PRODUCT_REFERENCE`; `@VOICE_REFERENCE` (cloned voice).
[0.00–3.50s — SHOT 1 BEDROOM] 50mm MCU holding `@PRODUCT_REFERENCE`: *"First thing I grab at 7 AM..."* HARD CUT.
[3.50–7.00s — SHOT 2 KITCHEN] 50mm MCU: *"...never leaves my side through coffee..."* HARD CUT.
[7.00–10.00s — SHOT 3 DESK] 50mm MCU: *"...or deep work. Link below."* END STATE: Smile through 10.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`), `@OUTFIT_REFERENCE`, and `@PRODUCT_REFERENCE` (Omni Reference) across 3 sequential 50mm MCU clips: Bedroom (`0–3.5s`) -> Kitchen (`3.5–7s`) -> Studio Desk (`7–10s`), synced to `@VOICE_REFERENCE`.

## How to Generate

1. **Pre-generation preparation:** Prepare 3-panel `@PERSON_REFERENCE`, `@PRODUCT_REFERENCE`, and 10s `@VOICE_REFERENCE` audio.
2. **Reference images:** Attach all 3 references on every shot.
3. **Initial image / last frame:** Keep product hand position identical across all 3 starting keyframes.
4. **Main action & subject movement:** Keep case steady in hand so it doesn't blur.
5. **Camera & lighting control:** Match `5000K` left daylight across all 3 rooms.
6. **Continuity & iteration:** Add kinetic captions in post.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Keeping hand placement identical turns 3 locations into a smooth visual rhythm.

## Recommended Settings

- **Happy Wan:** 3 short I2V clips + lip-sync.
- **Seedance:** Multi-shot 10s with `@VOICE_REFERENCE` on 2.5+.
- **Kling:** `Bind Face Subject` + Omni Reference.

## Common Mistakes

- **Changing product hand from left to right mid-cut:** Feels jarring in a 10s reel.

## Improvement Tips

- **Pass 2:** Add subtle case-snap SFX at `1.0s` in post.

## Research References

- Morning Routine 3-Location Tech UGC (VideoDatabase / Adverra Studio), Research Date: 2026-12-31, Observed technique: 3-room morning carry proof in 10s; transformed into an original personalised spot.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

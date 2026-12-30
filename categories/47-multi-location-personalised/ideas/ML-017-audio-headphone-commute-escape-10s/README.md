# ML-017: 10-Second 3-Location Audio Escape — Metro to Quiet Park

Category: 47. Multi-Location Personalised Videos
Subcategory: Multi-Location Product Promotion
Concept ID: ML-017
Target Audience: Audio tech brands, commuter lifestyle creators, and UGC marketers
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts
Duration: 10 seconds
Difficulty: Beginner
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Using `@PERSON_REFERENCE`, `@PRODUCT_REFERENCE` (matte-black ANC over-ear headphones), and `@VOICE_REFERENCE`, a commuter speaks calmly across 3 urban transit locations in 10 seconds—Loud Metro Platform (`0–3.5s`), Busy City Crosswalk (`3.5–7s`), and Serene Sunlit Park (`7–10s`)—showing how one pair of headphones turns any commute into peace.

## Creative Objective

Promote wireless ANC headphones across 3 real-world commuter environments in 10 seconds.

## Why This Concept Works

Rapid transit cuts paired with calm presenter delivery demonstrate emotional noise isolation visually.

## Visual Hook

At `0.00s`, `@PERSON_REFERENCE` wears `@PRODUCT_REFERENCE` on a busy metro platform speaking immediately in `@VOICE_REFERENCE`.

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.
  - `@OUTFIT_REFERENCE` — Charcoal trench coat over grey knit.
  - `@PRODUCT_REFERENCE` — Matte-black over-ear wireless ANC headphones.
  - `@VOICE_REFERENCE` — Authorized cloned voice.
  - **Do Not Inherit:** Do not inherit grey studio backdrops from `@PERSON_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16, 24fps natural motion
- 3 shots (`3.5s + 3.5s + 3.0s = 10s`) at locked 65mm MCU
- Continuous `@VOICE_REFERENCE` track

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — controlled production set)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-black over-ear wireless ANC headphones.); `@OUTFIT_REFERENCE` (Charcoal trench coat over grey knit.)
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
Description: Metro Platform — 65mm MCU wearing `@PRODUCT_REFERENCE` with blurred commuters behind. HARD CUT.

Scene 2 (`3.50–7.00s`):
Duration: 3.5 seconds.
Description: City Crosswalk — 65mm MCU wearing `@PRODUCT_REFERENCE` with blurred city traffic behind. HARD CUT.

Scene 3 (`7.00–10.00s`):
Duration: 3 seconds.
Description: Quiet Sunlit Park — 65mm MCU wearing `@PRODUCT_REFERENCE` smiling calmly under green trees. `END STATE`: Peaceful smile through `10.00s`.

## Main Production Prompt

### A. Video Objective
Promote wireless ANC headphones across 3 commuter locations in 10 seconds using `@PERSON_REFERENCE`, `@PRODUCT_REFERENCE`, and `@VOICE_REFERENCE`.

### B. Visual Style
Photorealistic urban lifestyle tech commercial, ARRI Alexa 35 aesthetic. Palette: matte black (`#1A1B1E`), charcoal coat (`#2E3136`), and sunlit park green (`#3B5E3C`).

### C. Subject Description & Acting Task
One commuter (`@PERSON_REFERENCE`) in `@OUTFIT_REFERENCE` wearing `@PRODUCT_REFERENCE` cleanly over both ears.
- **SCENE DIRECTION:** Calm oasis amidst city rush.
- **MOTIVE:** Share how ANC transforms daily commuting.
- **GOAL:** Make quiet focus feel effortless across all 3 locations.
- **OBSTACLE:** Chaotic city environments.
- **TACTIC:** Keep expression serene and vocal delivery intimate across every cut.
- **Gaze & Blink Safety:** Natural lens contact; natural blink cadence.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** `@PERSON_REFERENCE` centered in 65mm chest-up framing across all 3 locations.
- **Prop Continuity:** Exact same matte-black `@PRODUCT_REFERENCE` headphones seated cleanly over ears in all 3 shots.

### E. Cinematography
65mm eye-level MCU across all 3 locations. Hard cuts at `3.50s` and `7.00s`.

### F. Lighting
Cool metro fluorescent (`5600K`) -> overcast street (`5200K`) -> warm sunlit park (`4200K`).

### G. Motion, Physics & Action Timing
- **Physics:** Headphones remain seated securely over hair/ears without sliding; charcoal coat collar sits naturally.
- **0.00–3.50s — METRO:** *"Subway roar, city traffic..."* HARD CUT.
- **3.50–7.00s — CROSSWALK:** *"...all disappears the second these go on..."* HARD CUT.
- **7.00–10.00s — PARK:** *"...so every commute feels quiet. Link below."* `END STATE`: Peaceful smile through `10.00s`.

### H. Audio
Continuous intimate `@VOICE_REFERENCE` dialogue (`0.2–9.6s`) over muted, muffled city background (proving ANC isolation). No music, no subtitles.

### I. Ending
65mm sunlit park portrait smiling peacefully while wearing `@PRODUCT_REFERENCE` through `10.00s`.

### J. Negative Instructions & Continuity Lock
1. Identical `@PERSON_REFERENCE`, `@OUTFIT_REFERENCE`, and `@PRODUCT_REFERENCE` across all 3 shots.
2. Zero headphone morphing into earbuds and zero studio grey backdrop bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (3 short I2V clips + `@VOICE_REFERENCE` lip-sync)

[3 short 65mm I2V clips anchored on `@PERSON_REFERENCE` + `@PRODUCT_REFERENCE`, excluding studio backdrop] Shot 1 (0–3.5s): Busy metro platform MCU wearing matte-black over-ear headphones. Shot 2 (3.5–7s): City crosswalk MCU wearing same headphones. Shot 3 (7–10s): Quiet sunlit park MCU smiling peacefully wearing same headphones. Negative prompt: headphone morphing, outfit change, deformed background people, studio grey backdrop.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (charcoal trench coat); `@PRODUCT_REFERENCE` (matte-black ANC headphones); `@VOICE_REFERENCE` (cloned voice).
[0.00–3.50s — SHOT 1 METRO] 65mm MCU wearing `@PRODUCT_REFERENCE`: *"Subway roar, city traffic..."* HARD CUT.
[3.50–7.00s — SHOT 2 CROSSWALK] 65mm MCU: *"...all disappears the second these go on..."* HARD CUT.
[7.00–10.00s — SHOT 3 PARK] 65mm MCU: *"...so every commute feels quiet. Link below."* END STATE: Smile through 10.00s.
AUDIO: Intimate `@VOICE_REFERENCE` over muffled city stillness. No music, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`), `@OUTFIT_REFERENCE`, and `@PRODUCT_REFERENCE` (Omni Reference) across 3 sequential 65mm MCU clips: Metro (`0–3.5s`) -> Crosswalk (`3.5–7s`) -> Sunlit Park (`7–10s`), synced to `@VOICE_REFERENCE`.

## How to Generate

1. **Pre-generation preparation:** Prepare 3-panel `@PERSON_REFERENCE`, `@PRODUCT_REFERENCE`, and 10s `@VOICE_REFERENCE` audio.
2. **Reference images:** Attach all 3 references on every shot.
3. **Initial image / last frame:** Keep headphones already seated cleanly on head in all 3 keyframes.
4. **Main action & subject movement:** Keep head movements gentle so earcups stay locked.
5. **Camera & lighting control:** Keep 65mm portrait framing identical.
6. **Continuity & iteration:** Add kinetic captions in post-production.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Keeping the headphones already worn across all 3 keyframes eliminates hand-lifting occlusion artifacts.

## Recommended Settings

- **Happy Wan:** 3 short I2V clips + lip-sync.
- **Seedance:** Multi-shot 10s with `@VOICE_REFERENCE` on 2.5+.
- **Kling:** `Bind Face Subject` + Omni Reference.

## Common Mistakes

- **Prompting "sharp-focused crowds behind":** Keep backgrounds softly blurred (`f/2.4`) so commuters look natural.

## Improvement Tips

- **Pass 2:** Add a subtle muffled-to-clear audio transition at `3.5s` in post.

## Research References

- Commuter Audio 3-Location Reels (Adverra Studio / VideoDatabase), Research Date: 2026-12-31, Observed technique: Metro -> Crosswalk -> Park 10s isolation proof; transformed into an original personalised headphone spot.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

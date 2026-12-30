# ML-007: 10-Second Remote Work Freedom — Cafe to Mountain Cabin Jump

Category: 47. Multi-Location Personalised Videos
Subcategory: Two-Location Contrast
Concept ID: ML-007
Target Audience: Remote founders, SaaS marketers, and digital nomad creators
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts
Duration: 10 seconds
Difficulty: Beginner
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`, a remote founder opens in a noisy, crowded city coffee shop (`0–5s`) and snaps cleanly at `5.00s` onto a serene sunlit mountain cabin deck (`5–10s`) while finishing one seamless 10-second thought about location freedom.

## Creative Objective

Visualize remote-work lifestyle contrast in 10 seconds using cloned likeness and cloned voice.

## Why This Concept Works

Contrasting cramped urban cafe noise with open pine-mountain serenity in 10 seconds triggers instant aspiration and saves.

## Visual Hook

At `0.00s`, `@PERSON_REFERENCE` speaks over cafe chatter behind a laptop (`0–5s`), snapping cleanly at `5.00s` to crisp pine-mountain air.

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.
  - `@OUTFIT_REFERENCE` — Warm heather-grey knit crewneck.
  - `@VOICE_REFERENCE` — Authorized cloned voice.
  - `@LOCATION_REFERENCE` — Busy City Cafe + Mountain Cabin Deck.
  - **Do Not Inherit:** Do not inherit grey studio backdrops from `@PERSON_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16, 24fps natural motion
- 2 shots (`5s + 5s = 10s`) at locked 65mm eye-level MCU
- Continuous `@VOICE_REFERENCE` track

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Busy City Cafe + Mountain Cabin Deck.)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Warm heather-grey knit crewneck.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0.00–5.00s, Scene 2: 5.00–10.00s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (`0.00–5.00s`)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (`5.00–10.00s`)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (`0.00–5.00s`):
Duration: 5 seconds.
Description: Busy City Cafe — 65mm MCU with blurred patrons behind `@PERSON_REFERENCE`. HARD CUT.

Scene 2 (`5.00–10.00s`):
Duration: 5 seconds.
Description: Mountain Cabin Deck — Identical 65mm MCU with sunlit pine valley behind. `END STATE`: Relaxed smile through `10.00s`.

## Main Production Prompt

### A. Video Objective
Deliver a crisp 10-second remote-freedom contrast reel using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`.

### B. Visual Style
Photorealistic modern lifestyle cinema, ARRI Alexa 35 aesthetic. Palette shifts from busy warm cafe tones (`#4A3828`) to crisp alpine pine daylight (`#3D5A45` / `#E8D4A8`).

### C. Subject Description & Acting Task
One creator (`@PERSON_REFERENCE`) in `@OUTFIT_REFERENCE` (heather-grey crewneck).
- **SCENE DIRECTION:** Quietly grateful for remote flexibility.
- **MOTIVE:** Contrast old office commutes with modern freedom.
- **GOAL:** Land the `5.00s` location snap cleanly.
- **OBSTACLE:** Distracting cafe background.
- **TACTIC:** Keep eye-line locked calmly on lens across the cut.
- **Gaze & Blink Safety:** Natural engaged gaze and blink cadence.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** `@PERSON_REFERENCE` centered at identical 65mm chest-up height in both shots.
- **Prop Continuity:** Exact same heather-grey crewneck across both shots.

### E. Cinematography
65mm portrait lens locked at eye level across both shots. Hard cut at `5.00s`.

### F. Lighting
Shot 1: Mixed warm cafe tungsten (`3400K`). Shot 2: Crisp golden mountain sunlight (`4600K`) with soft sky fill.

### G. Motion, Physics & Action Timing
- **Physics:** Knit crewneck folds naturally; mountain breeze stirs hair gently in Shot 2.
- **0.00–5.00s — CITY CAFE:** *"Same laptop, same team, same Tuesday morning..."* HARD CUT.
- **5.00–10.00s — MOUNTAIN CABIN:** *"...completely different view outside the window."* `END STATE`: Warm smile through `10.00s`.

### H. Audio
Continuous `@VOICE_REFERENCE` dialogue (`0.3–9.4s`) + subtle cafe murmur (`0–5s`) cutting cleanly to quiet mountain breeze (`5–10s`). No music, no subtitles.

### I. Ending
65mm sunlit mountain cabin portrait smiling calmly through `10.00s`.

### J. Negative Instructions & Continuity Lock
1. Identical `@PERSON_REFERENCE` face and heather-grey crewneck across both shots.
2. Zero studio grey backdrop bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (2x 5s I2V clips + `@VOICE_REFERENCE` lip-sync)

[Shot 1 — 5s I2V] 65mm eye-level MCU of `@PERSON_REFERENCE` in a heather-grey crewneck inside a busy city cafe (`@LOCATION_REFERENCE`); exclude studio backdrop. [Shot 2 — 5s I2V] Identical 65mm scale on a sunlit pine-mountain cabin deck with gentle mountain breeze, ending on a relaxed smile. Negative prompt: outfit change, scale jump, facial morphing, studio grey backdrop.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (heather-grey crewneck); `@VOICE_REFERENCE` (cloned voice).
[0.00–5.00s — SHOT 1 CAFE] 65mm MCU: *"Same laptop, same team, same Tuesday morning..."* HARD CUT.
[5.00–10.00s — SHOT 2 CABIN] Identical 65mm MCU on sunlit mountain deck: *"...completely different view outside the window."* END STATE: Smile through 10.00s.
AUDIO: Continuous `@VOICE_REFERENCE` + cafe-to-mountain ambience shift. No music, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across two 5s 65mm MCU clips: Busy Cafe (`0–5s`) -> Sunlit Mountain Cabin Deck (`5–10s`), synced to `@VOICE_REFERENCE`.

## How to Generate

1. **Pre-generation preparation:** Prepare 3-panel `@PERSON_REFERENCE`, 2 keyframes, and 10s `@VOICE_REFERENCE` audio.
2. **Reference images:** Attach `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE` on both shots.
3. **Initial image / last frame:** Align eye-line height identically in both keyframes.
4. **Main action & subject movement:** Keep posture steady for a crisp `5.00s` snap.
5. **Camera & lighting control:** Match 65mm chest-up scale.
6. **Continuity & iteration:** Add subtle whoosh SFX at `5.00s` in post.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** The `5.00s` acoustic + visual shift from cafe chatter to alpine stillness doubles emotional impact.

## Recommended Settings

- **Happy Wan:** 2x 5s I2V clips + lip-sync.
- **Seedance:** Multi-shot 10s with `@VOICE_REFERENCE` on 2.5+.
- **Kling:** `Bind Face Subject` + Omni Reference.

## Common Mistakes

- **Changing sweater color between Shot 1 and Shot 2:** Breaks the "same Tuesday morning" illusion.

## Improvement Tips

- **Pass 2:** Add subtle bold captions (*"Same Tuesday. Different view."*) in post.

## Research References

- Remote Lifestyle Contrast Reels (Instagram Reels / VideoDatabase), Research Date: 2026-12-31, Observed technique: 5s urban-to-nature contrast cut; transformed into an original 10s personalised clip.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# ML-004: 10-Second Day-to-Night Lighting & Location Flip

Category: 47. Multi-Location Personalised Videos
Subcategory: Two-Location Contrast
Concept ID: ML-004
Target Audience: Creators, productivity apps, and lifestyle brands
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts
Duration: 10 seconds
Difficulty: Beginner
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`, a creator starts in a bright `5600K` morning workspace (`0–5s`) and snaps cleanly at `5.00s` into a moody `2800K` evening neon rooftop terrace (`5–10s`) while finishing one seamless thought.

## Creative Objective

Create an effortless "morning-to-night" visual contrast in 10 seconds with zero wardrobe drift.

## Why This Concept Works

Day-to-night lighting flips are among the highest-saving short-form transitions because the dramatic color temperature jump (`5600K` cool -> `2800K` warm amber/neon) resets viewer attention instantly at `5.00s`.

## Visual Hook

At `0.00s`, bright morning sunlight hits `@PERSON_REFERENCE` at a sunlit desk speaking immediately, then snaps at `5.00s` to warm evening rooftop lights.

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.
  - `@OUTFIT_REFERENCE` — Navy crewneck sweater.
  - `@VOICE_REFERENCE` — Authorized cloned voice.
  - `@LOCATION_REFERENCE` — Morning Desk + Evening Rooftop Terrace.
  - **Do Not Inherit:** Do not inherit grey studio backdrops from `@PERSON_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16, 24fps natural motion
- 2 shots (`5s + 5s = 10s`) with locked 75mm MCU framing
- Continuous `@VOICE_REFERENCE` track

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Morning Desk + Evening Rooftop Terrace.)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Navy crewneck sweater.)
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
Description: Morning Studio Desk — 75mm eye-level MCU in crisp `5600K` daylight. `END STATE`: Slight hand snap/gesture. HARD CUT.

Scene 2 (`5.00–10.00s`):
Duration: 5 seconds.
Description: Evening Rooftop Terrace — 75mm eye-level MCU in warm `2800K` string-light bokeh. `END STATE`: Relaxed smile held through `10.00s`.

## Main Production Prompt

### A. Video Objective
Deliver a crisp 10-second day-to-night personalised transition using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`.

### B. Visual Style
Photorealistic creator cinema, ARRI Alexa 35 aesthetic, sharp color temperature contrast (`5600K` morning crispness -> `2800K` warm evening bokeh).

### C. Subject Description & Acting Task
One creator (`@PERSON_REFERENCE`) in `@OUTFIT_REFERENCE` (navy crewneck sweater).
- **SCENE DIRECTION:** Calm focus transitioning to evening satisfaction.
- **MOTIVE:** Contrast morning planning with evening payoff.
- **GOAL:** Make the `5.00s` cut feel effortless.
- **OBSTACLE:** Static 10s talking heads feel flat.
- **TACTIC:** Keep posture steady; let light and background carry the drama.
- **Gaze & Blink Safety:** Natural lens contact and blink cadence.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** `@PERSON_REFERENCE` centered at identical 75mm chest-up height in both shots.
- **Prop Continuity:** Exact same navy crewneck sweater across both shots.

### E. Cinematography
75mm eye-level MCU locked in both shots. Hard cut at `5.00s`.

### F. Lighting
Shot 1: Cool-neutral `5600K` morning window key. Shot 2: Warm `2800K` rooftop string-light rim + soft frontal fill.

### G. Motion, Physics & Action Timing
- **Physics:** Natural breathing, sweater creases, gentle evening breeze on hair in Shot 2.
- **0.00–5.00s — MORNING DESK:** *"What you build quietly at 8 AM..."* HARD CUT.
- **5.00–10.00s — EVENING ROOFTOP:** *"...is what gives you freedom by 8 PM."* `END STATE`: Warm smile through `10.00s`.

### H. Audio
Continuous `@VOICE_REFERENCE` dialogue (`0.4–4.6s`, `5.2–9.4s`) + subtle room tone shift. No music, no subtitles.

### I. Ending
75mm warm evening rooftop portrait smiling calmly through `10.00s`.

### J. Negative Instructions & Continuity Lock
1. Identical `@PERSON_REFERENCE` face and navy sweater across both shots.
2. Identical 75mm chest-up framing height.
3. Zero studio grey backdrop bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (2x 5s I2V clips + `@VOICE_REFERENCE` lip-sync)

[Shot 1 — 5s I2V] 75mm eye-level MCU of `@PERSON_REFERENCE` in a navy crewneck sweater at a bright `5600K` morning studio desk (`@LOCATION_REFERENCE`); exclude studio backdrop. [Shot 2 — 5s I2V] Identical 75mm scale on a warm `2800K` evening rooftop terrace with soft string-light bokeh, ending on a relaxed smile. Negative prompt: outfit change, scale jump, facial morphing, studio grey backdrop.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (navy sweater); `@VOICE_REFERENCE` (cloned voice).
[0.00–5.00s — SHOT 1 MORNING] 75mm MCU at bright `5600K` desk: *"What you build quietly at 8 AM..."* HARD CUT.
[5.00–10.00s — SHOT 2 EVENING] Identical 75mm MCU on `2800K` warm rooftop terrace: *"...is what gives you freedom by 8 PM."* END STATE: Smile through 10.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across two 5s 75mm MCU clips: Morning `5600K` Desk (`0–5s`) -> Evening `2800K` Rooftop (`5–10s`), synced to `@VOICE_REFERENCE`.

## How to Generate

1. **Pre-generation preparation:** Prepare 3-panel `@PERSON_REFERENCE`, 2 keyframes (Morning Desk & Evening Rooftop), and 10s `@VOICE_REFERENCE` audio.
2. **Reference images:** Attach `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE` on both shots.
3. **Initial image / last frame:** Align eye-line height in both keyframes.
4. **Main action & subject movement:** Keep head centered for a crisp `5.00s` cut.
5. **Camera & lighting control:** Contrast `5600K` morning vs. `2800K` evening.
6. **Continuity & iteration:** Add a soft whoosh SFX at `5.00s` in post.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Keeping the person centered while flipping `5600K -> 2800K` creates maximum visual drama with minimal motion risk.

## Recommended Settings

- **Happy Wan:** 2x 5s I2V clips + lip-sync.
- **Seedance:** Multi-shot 10s with `@VOICE_REFERENCE` on 2.5+.
- **Kling:** `Bind Face Subject` + Omni Reference.

## Common Mistakes

- **Shifting face position left/right between Shot 1 and Shot 2:** Weakens the match-cut snap.

## Improvement Tips

- **Pass 2:** Add a subtle finger-snap or nod right at `4.80s` to motivate the cut.

## Research References

- Lighting Flip & Day-to-Night Reel Pattern (Qaushik Labs / VideoDatabase), Research Date: 2026-12-31, Observed technique: Locked-position `5600K -> 2800K` flip; transformed into an original 10s personalised clip.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

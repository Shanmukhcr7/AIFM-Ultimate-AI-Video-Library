# ML-015: 10-Second Book Author Launch — Quiet Library to Sunlit Park

Category: 47. Multi-Location Personalised Videos
Subcategory: Publishing & Creator Launch
Concept ID: ML-015
Target Audience: Authors, newsletter writers, and info-product creators
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts
Duration: 10 seconds
Difficulty: Beginner
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Using `@PERSON_REFERENCE`, `@PRODUCT_REFERENCE` (clean hardcover book), and `@VOICE_REFERENCE`, an author opens in a quiet wood-paneled library (`0–5s`) and snaps cleanly at `5.00s` onto a sunlit autumn park bench (`5–10s`), pitching their new book in 10 warm, personal seconds.

## Creative Objective

Turn a static book launch graphic into a warm, human 10-second multi-location invitation.

## Why This Concept Works

Moving from "where it was written" (`library`) to "where you'll read it" (`sunlit park`) makes a book launch feel personal and inviting.

## Visual Hook

At `0.00s`, `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` in warm library lamp light speaking immediately in `@VOICE_REFERENCE`.

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.
  - `@OUTFIT_REFERENCE` — Warm camel merino turtleneck.
  - `@PRODUCT_REFERENCE` — Minimalist hardcover book with clean cover art.
  - `@VOICE_REFERENCE` — Authorized cloned voice.
  - **Do Not Inherit:** Do not inherit grey studio backdrops from `@PERSON_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16, 24fps natural motion
- 2 shots (`5s + 5s = 10s`) at 65mm eye-level MCU
- Continuous `@VOICE_REFERENCE` track

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — controlled production set)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist hardcover book with clean cover art.); `@OUTFIT_REFERENCE` (Warm camel merino turtleneck.)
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
Description: Wood-Paneled Library — 65mm MCU holding `@PRODUCT_REFERENCE` at chest height. HARD CUT.

Scene 2 (`5.00–10.00s`):
Duration: 5 seconds.
Description: Sunlit Park Bench — Identical 65mm MCU in golden afternoon leaves holding `@PRODUCT_REFERENCE`. `END STATE`: Warm smile through `10.00s`.

## Main Production Prompt

### A. Video Objective
Promote a book launch in 10 seconds across 2 reading environments using `@PERSON_REFERENCE`, `@PRODUCT_REFERENCE`, and `@VOICE_REFERENCE`.

### B. Visual Style
Photorealistic literary lifestyle cinema, ARRI Alexa 35 aesthetic. Palette: camel merino (`#B88D5E`), warm library oak (`#4A311E`), and golden park sunlight (`#E8B868`).

### C. Subject Description & Acting Task
One author (`@PERSON_REFERENCE`) in `@OUTFIT_REFERENCE` (camel turtleneck) holding `@PRODUCT_REFERENCE`.
- **SCENE DIRECTION:** Warm, humble invitation to read something meaningful.
- **MOTIVE:** Share two years of writing with readers.
- **GOAL:** Drive link-in-bio preorders in 10 seconds.
- **OBSTACLE:** Book promos often feel dry.
- **TACTIC:** Hold book steadily at chest height and speak warmly across the `5.00s` cut.
- **Gaze & Blink Safety:** Warm engaged lens contact; natural blink cadence.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** `@PERSON_REFERENCE` centered in 65mm chest-up framing; `@PRODUCT_REFERENCE` held steadily in left/right hand at chest level.
- **Prop Continuity:** Exact same hardcover book and camel turtleneck across both shots.

### E. Cinematography
65mm portrait lens locked at eye level across both locations. Hard cut at `5.00s`.

### F. Lighting
Shot 1: Warm `3000K` library lamp light. Shot 2: Golden `3600K` afternoon park sunbeams filtering through leaves.

### G. Motion, Physics & Action Timing
- **Physics:** Rigid hardcover book held steadily with natural 5-finger grip; gentle park breeze stirs hair slightly in Shot 2.
- **0.00–5.00s — LIBRARY:** *"I spent two years writing this in quiet rooms..."* HARD CUT.
- **5.00–10.00s — PARK BENCH:** *"...so you can carry it anywhere. Grab your copy below."* `END STATE`: Warm smile through `10.00s`.

### H. Audio
Continuous `@VOICE_REFERENCE` dialogue (`0.3–9.6s`) + quiet library stillness cutting to soft park breeze (`5–10s`). No music, no subtitles.

### I. Ending
65mm sunlit park portrait smiling warmly beside `@PRODUCT_REFERENCE` through `10.00s`.

### J. Negative Instructions & Continuity Lock
1. Identical `@PERSON_REFERENCE`, `@OUTFIT_REFERENCE`, and `@PRODUCT_REFERENCE` across both shots.
2. Zero studio grey backdrop bleed and natural 5-finger grip.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (2x 5s I2V clips + `@VOICE_REFERENCE` lip-sync)

[Shot 1 — 5s I2V] 65mm eye-level MCU of `@PERSON_REFERENCE` in a camel turtleneck holding `@PRODUCT_REFERENCE` (hardcover book) in a warm wood-paneled library; exclude studio backdrop. [Shot 2 — 5s I2V] Identical 65mm scale on a sunlit autumn park bench holding `@PRODUCT_REFERENCE`, ending on a warm smile. Negative prompt: warped book cover, deformed fingers, outfit change, studio grey backdrop.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (camel turtleneck); `@PRODUCT_REFERENCE` (hardcover book); `@VOICE_REFERENCE` (cloned voice).
[0.00–5.00s — SHOT 1 LIBRARY] 65mm MCU: *"I spent two years writing this in quiet rooms..."* HARD CUT.
[5.00–10.00s — SHOT 2 PARK] 65mm MCU in golden park light: *"...so you can carry it anywhere. Grab your copy below."* END STATE: Smile through 10.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`), `@OUTFIT_REFERENCE`, and `@PRODUCT_REFERENCE` (Omni Reference) across two 5s 65mm MCU clips: Wood-Paneled Library (`0–5s`) -> Sunlit Park Bench (`5–10s`), synced to `@VOICE_REFERENCE`.

## How to Generate

1. **Pre-generation preparation:** Prepare 3-panel `@PERSON_REFERENCE`, `@PRODUCT_REFERENCE`, and 10s `@VOICE_REFERENCE` audio.
2. **Reference images:** Attach all 3 references on both shots.
3. **Initial image / last frame:** Keep book angle and eye-line height identical across both keyframes.
4. **Main action & subject movement:** Keep book steady at chest height so cover stays sharp.
5. **Camera & lighting control:** Match 65mm chest-up scale.
6. **Continuity & iteration:** Add crisp book title/preorder CTA in post-production.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Contrasting the quiet writing room with an outdoor sunlit park makes the book launch feel warm and human.

## Recommended Settings

- **Happy Wan:** 2x 5s I2V clips + lip-sync.
- **Seedance:** Multi-shot 10s with `@VOICE_REFERENCE` on 2.5+.
- **Kling:** `Bind Face Subject` + Omni Reference.

## Common Mistakes

- **Waving the book rapidly in front of the face:** Causes cover warping and face occlusion.

## Improvement Tips

- **Pass 2:** Add *"faint golden autumn leaves drifting softly in the out-of-focus park background"* in Shot 2.

## Research References

- Author Launch 2-Location Reels (Instagram Reels / VideoDatabase), Research Date: 2026-12-31, Observed technique: Writing-space to reading-space 5s cut; transformed into an original 10s book launch spot.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# ML-005: 20-Second Luxury Property & Travel Host Walkthrough

Category: 47. Multi-Location Personalised Videos
Subcategory: Hospitality & Real Estate Presenter
Concept ID: ML-005
Target Audience: Real estate agents, boutique hotel owners, and travel hosts
Recommended Platform: Instagram Reels / YouTube Shorts / LinkedIn
Duration: 20 seconds
Difficulty: Intermediate
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`, a host guides viewers through 3 luxury spaces in 20 seconds—a double-height limestone Lobby (`0–7s`), a sunlit Sea-View Balcony (`7–14s`), and a twilight Infinity Pool Deck (`14–20s`)—without ever leaving their home studio.

## Creative Objective

Turn static architectural listings into high-trust, presenter-led 20-second luxury tours using cloned likeness and cloned voice.

## Why This Concept Works

Human-hosted walkthroughs convert significantly better than empty room slideshows because viewers mirror the host's calm presence while absorbing the architecture.

## Visual Hook

At `0.00s`, `@PERSON_REFERENCE` stands in a grand limestone lobby gesturing slightly toward the sunlit atrium behind, speaking immediately in `@VOICE_REFERENCE`.

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.
  - `@OUTFIT_REFERENCE` — Tailored sand-beige linen blazer over white shirt.
  - `@VOICE_REFERENCE` — Authorized cloned voice.
  - `@LOCATION_REFERENCE` — 3 luxury hospitality spaces (Lobby, Balcony, Pool Deck).
  - **Do Not Inherit:** Do not inherit grey studio backdrops from `@PERSON_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16, 24fps natural motion
- 3 shots (`7s + 7s + 6s = 20s`) at 50mm–65mm medium framing
- Continuous `@VOICE_REFERENCE` track

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — 3 luxury hospitality spaces (Lobby, Balcony, Pool Deck).)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Tailored sand-beige linen blazer over white shirt.)
- **Total Scenes Required:** 3 scene(s) (Scene 1: 0.00–7.00s, Scene 2: 7.00–14.00s, Scene 3: 14.00–20.00s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (`0.00–7.00s`)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (`7.00–14.00s`)](prompts/scenes/scene-02.md)
  - [Scene 3 Prompt (`14.00–20.00s`)](prompts/scenes/scene-03.md)

## Scene Breakdown

Scene 1 (`0.00–7.00s`):
Duration: 7 seconds.
Description: Limestone Lobby — 50mm eye-level medium shot; host welcomes viewers and gestures smoothly toward the atrium. HARD CUT.

Scene 2 (`7.00–14.00s`):
Duration: 7 seconds.
Description: Sea-View Balcony — 50mm medium shot with sparkling ocean horizon behind; host speaks calmly in afternoon breeze. HARD CUT.

Scene 3 (`14.00–20.00s`):
Duration: 6 seconds.
Description: Twilight Pool Deck — 65mm MCU beside warm glowing pool lanterns delivering the booking CTA. `END STATE`: Warm inviting smile through `20.00s`.

## Main Production Prompt

### A. Video Objective
Deliver a polished 20-second luxury property tour hosted by `@PERSON_REFERENCE` speaking in `@VOICE_REFERENCE` across 3 architectural spaces.

### B. Visual Style
Photorealistic luxury hospitality commercial, ARRI Alexa 35 aesthetic, warm limestone (`#D9D0C1`), azure sea (`#2B7A9B`), and twilight amber (`#E09A48`).

### C. Subject Description & Acting Task
One host (`@PERSON_REFERENCE`) in `@OUTFIT_REFERENCE` (sand-beige linen blazer).
- **SCENE DIRECTION:** Welcoming a VIP guest onto a private terrace.
- **MOTIVE:** Showcase the property's calm luxury effortlessly.
- **GOAL:** Make the viewer picture themselves staying there.
- **OBSTACLE:** Generic real-estate voiceovers feel cold.
- **TACTIC:** Keep movements unhurried and poised; gesture naturally toward the architecture.
- **Gaze & Blink Safety:** Warm engaged lens contact; natural blink cadence.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** `@PERSON_REFERENCE` positioned slightly left-of-center in Shots 1–2 so architecture/ocean opens cleanly on the right; centered in Shot 3 MCU.
- **Prop Continuity:** Exact same sand-beige linen blazer and white shirt across all 3 spaces.

### E. Cinematography
Shots 1 & 2: 50mm eye-level medium shot with gentle 5% dolly-in. Shot 3: 65mm eye-level MCU. Hard cuts at `7.00s` and `14.00s`.

### F. Lighting
Shot 1: Soft architectural daylight (`5000K`). Shot 2: Bright coastal afternoon sun (`5400K`). Shot 3: Warm twilight pool lantern glow (`2900K`) + soft fill.

### G. Motion, Physics & Action Timing
- **Physics:** Linen blazer drapes naturally; gentle coastal breeze stirs hair slightly in Shot 2; pool water ripples softly behind Shot 3.
- **0.00–7.00s — LOBBY:** *"Step inside where limestone warmth meets quiet coastal light."* HARD CUT.
- **7.00–14.00s — BALCONY:** *"Every suite opens directly onto uninterrupted ocean views..."* HARD CUT.
- **14.00–20.00s — POOL DECK:** *"...and evenings like this. Book your private stay below."* `END STATE`: Warm smile through `20.00s`.

### H. Audio
Continuous `@VOICE_REFERENCE` dialogue (`0.3–19.5s`) + subtle lobby echo, soft ocean breeze (`7–14s`), and gentle evening water lap (`14–20s`). No music, no subtitles.

### I. Ending
65mm twilight pool deck portrait smiling warmly with glowing water bokeh behind, held steady through `20.00s`.

### J. Negative Instructions & Continuity Lock
1. Identical `@PERSON_REFERENCE` face and sand-beige blazer across all 3 locations.
2. Zero warped architectural verticals and zero studio grey backdrop bleed.
3. Natural 5-finger gestures; hands stay below chin level.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (3 chained I2V clips + `@VOICE_REFERENCE` lip-sync)

[3 I2V clips anchored on `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE`, excluding studio backdrop] Shot 1 (7s): Double-height limestone lobby, 50mm medium shot with gentle 5% dolly-in. Shot 2 (7s): Sea-view balcony in coastal breeze. Shot 3 (6s): Twilight infinity pool deck 65mm MCU with warm `2900K` lantern glow, ending on a welcoming smile. Negative prompt: warped architecture, outfit change, deformed hands, studio grey backdrop.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (sand-beige linen blazer); `@VOICE_REFERENCE` (cloned voice).
[0.00–7.00s — SHOT 1 LOBBY] 50mm medium shot: *"Step inside where limestone warmth meets quiet coastal light."* HARD CUT.
[7.00–14.00s — SHOT 2 BALCONY] 50mm coastal balcony: *"Every suite opens directly onto uninterrupted ocean views..."* HARD CUT.
[14.00–20.00s — SHOT 3 POOL DECK] 65mm MCU in warm `2900K` twilight: *"...and evenings like this. Book your private stay below."* END STATE: Warm smile through 20.00s.
AUDIO: Continuous `@VOICE_REFERENCE` + subtle room/ocean/pool ambience. No music, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across 3 sequential clips: Limestone Lobby (`0–7s`) -> Sea-View Balcony (`7–14s`) -> Twilight Pool Deck (`14–20s`), synced to `@VOICE_REFERENCE`.

## How to Generate

1. **Pre-generation preparation:** Prepare 3-panel `@PERSON_REFERENCE`, 3 property photos/plates (`@LOCATION_REFERENCE`), and 20s `@VOICE_REFERENCE` audio.
2. **Reference images:** Attach `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE` on all 3 shots.
3. **Initial image / last frame:** Composite `@PERSON_REFERENCE` into each property keyframe cleanly first.
4. **Main action & subject movement:** Keep gestures slow and welcoming.
5. **Camera & lighting control:** Keep vertical architectural lines straight (no wide-angle distortion).
6. **Continuity & iteration:** Add subtle property details or booking link in post-production captions.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Placing `@PERSON_REFERENCE` slightly off-center (`Shots 1–2`) lets the luxury architecture breathe in frame without shrinking the presenter's face.

## Recommended Settings

- **Happy Wan:** 3 I2V clips (7s + 7s + 6s) + lip-sync.
- **Seedance:** Multi-shot 20s with `@VOICE_REFERENCE` on 2.5+.
- **Kling:** `Bind Face Subject` + Omni Reference.

## Common Mistakes

- **Standing dead-center in front of the main architectural feature:** Blocks the view you are trying to sell.

## Improvement Tips

- **Pass 2:** Add *"soft warm pool water reflections dancing subtly on the limestone edge"* in Shot 3.

## Research References

- Presenter-Led Hospitality & Real Estate Reel Formats (Vimeo / VideoDatabase), Research Date: 2026-12-31, Observed technique: Off-center host framing across 3 signature property spaces; transformed into an original 20s personalised tour.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

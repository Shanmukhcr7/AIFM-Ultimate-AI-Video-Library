# ML-014: 20-Second Culinary Chef Origin — Market to Dining Table

Category: 47. Multi-Location Personalised Videos
Subcategory: Hospitality & Culinary Personal Brand
Concept ID: ML-014
Target Audience: Chefs, restaurant founders, and culinary creators
Recommended Platform: Instagram Reels / YouTube Shorts / TikTok
Duration: 20 seconds
Difficulty: Intermediate
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`, a chef takes viewers from dawn ingredient sourcing to evening service across 4 atmospheric spaces in 20 seconds—a Vibrant Spice Market (`0–5s`), a Stainless Prep Kitchen (`5–10s`), an Open Wood-Fire Grill (`10–15s`), and a Warm Candlelit Dining Room (`15–20s`).

## Creative Objective

Build culinary authenticity and drive restaurant bookings in 20 seconds using cloned likeness and cloned voice.

## Why This Concept Works

Four sensory culinary locations (market, prep, fire, table) communicate farm-to-table craftsmanship effortlessly.

## Visual Hook

At `0.00s`, `@PERSON_REFERENCE` stands amid colorful spice baskets in morning market light speaking immediately in `@VOICE_REFERENCE`.

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.
  - `@OUTFIT_REFERENCE` — Crisp matte-black chef jacket with rolled sleeves.
  - `@VOICE_REFERENCE` — Authorized cloned voice.
  - `@LOCATION_REFERENCE` — 4 culinary spaces (Spice Market, Prep Kitchen, Wood-Fire Grill, Candlelit Dining Room).
  - **Do Not Inherit:** Do not inherit grey studio backdrops from `@PERSON_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16, 24fps natural motion
- 4 shots (`5s + 5s + 5s + 5s = 20s`) at 65mm portrait framing
- Continuous `@VOICE_REFERENCE` track

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — 4 culinary spaces (Spice Market, Prep Kitchen, Wood-Fire Grill, Candlelit Dining Room).)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Crisp matte-black chef jacket with rolled sleeves.)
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
Description: Spice Market — 65mm MCU with colorful spice sacks blurred behind. HARD CUT.

Scene 2 (`5.00–10.00s`):
Duration: 5 seconds.
Description: Prep Kitchen — 65mm MCU with stainless steel counters behind. HARD CUT.

Scene 3 (`10.00–15.00s`):
Duration: 5 seconds.
Description: Wood-Fire Grill — 65mm MCU with warm glowing embers and subtle rising smoke behind. HARD CUT.

Scene 4 (`15.00–20.00s`):
Duration: 5 seconds.
Description: Candlelit Dining Room — 65mm MCU smiling warmly in `2800K` table light. `END STATE`: Welcoming chef smile through `20.00s`.

## Main Production Prompt

### A. Video Objective
Showcase culinary passion and end-to-end kitchen craft in 20 seconds using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`.

### B. Visual Style
Photorealistic culinary documentary, ARRI Alexa 35 aesthetic. Palette: matte black chef jacket (`#1C1E20`), warm turmeric/saffron market tones (`#D99438`), wood-fire ember (`#E06D2B`), and `2800K` dining glow.

### C. Subject Description & Acting Task
One chef (`@PERSON_REFERENCE`) in `@OUTFIT_REFERENCE` (matte-black chef jacket).
- **SCENE DIRECTION:** Passionate craftsman welcoming guests into his world.
- **MOTIVE:** Show the care behind every plate.
- **GOAL:** Drive weekend dinner reservations.
- **OBSTACLE:** Generic food reels lack human story.
- **TACTIC:** Speak warmly and unhurriedly across all 4 culinary stations.
- **Gaze & Blink Safety:** Engaged lens contact; natural blink cadence.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** `@PERSON_REFERENCE` centered in 65mm chest-up framing across all 4 locations.
- **Prop Continuity:** Identical matte-black chef jacket across all 4 shots.

### E. Cinematography
65mm spherical portrait lens across all 4 locations. Hard cuts at `5.00s`, `10.00s`, and `15.00s`.

### F. Lighting
Morning market sun (`4600K`) -> cool-neutral kitchen (`5000K`) -> warm fire glow (`3000K`) -> intimate candlelit dining (`2800K`).

### G. Motion, Physics & Action Timing
- **Physics:** Heavy cotton chef jacket creases naturally; subtle ember sparks/steam drift softly behind in Shot 3.
- **0.00–5.00s — MARKET:** *"Great food starts at six in the morning..."* HARD CUT.
- **5.00–10.00s — PREP:** *"...with fresh spices ground by hand..."* HARD CUT.
- **10.00–15.00s — GRILL:** *"...charred over live wood fire..."* HARD CUT.
- **15.00–20.00s — DINING ROOM:** *"...until it lands at your table tonight. Book below."* `END STATE`: Warm welcoming smile through `20.00s`.

### H. Audio
Continuous `@VOICE_REFERENCE` dialogue (`0.3–19.4s`) + subtle location ambience (market murmur -> kitchen prep -> soft fire crackle -> quiet dining room). No music, no subtitles.

### I. Ending
65mm candlelit dining room portrait smiling warmly through `20.00s`.

### J. Negative Instructions & Continuity Lock
1. Identical `@PERSON_REFERENCE` face and matte-black chef jacket across all 4 locations.
2. Zero studio grey backdrop bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (4x 5s I2V clips + `@VOICE_REFERENCE` lip-sync)

[4x 5s 65mm I2V clips anchored on `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE`, excluding studio backdrop] Shot 1: Morning spice market. Shot 2: Stainless prep kitchen. Shot 3: Wood-fire grill with warm ember bokeh behind. Shot 4: Candlelit dining room in `2800K` light, ending on a welcoming smile. Negative prompt: outfit change, facial morphing, deformed background diners, studio grey backdrop.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (matte-black chef jacket); `@VOICE_REFERENCE` (cloned voice).
[0.00–5.00s — SHOT 1 MARKET] 65mm MCU: *"Great food starts at six in the morning..."* HARD CUT.
[5.00–10.00s — SHOT 2 PREP] 65mm MCU: *"...with fresh spices ground by hand..."* HARD CUT.
[10.00–15.00s — SHOT 3 GRILL] 65mm MCU: *"...charred over live wood fire..."* HARD CUT.
[15.00–20.00s — SHOT 4 DINING] 65mm MCU: *"...until it lands at your table tonight. Book below."* END STATE: Smile through 20.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across 4 sequential 5s 65mm MCU clips: Spice Market -> Prep Kitchen -> Wood-Fire Grill -> Candlelit Dining Room, synced to `@VOICE_REFERENCE`.

## How to Generate

1. **Pre-generation preparation:** Prepare 3-panel `@PERSON_REFERENCE`, 4 culinary location plates, and 20s `@VOICE_REFERENCE` audio.
2. **Reference images:** Attach `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE` on all 4 shots.
3. **Initial image / last frame:** Keep eye-line height identical across all 4 keyframes.
4. **Main action & subject movement:** Keep chef's hands below chest height so jacket stays clean.
5. **Camera & lighting control:** Lock 65mm portrait scale across cuts.
6. **Continuity & iteration:** Add restaurant name and booking link in post-production.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Moving from `4600K` dawn market to `2800K` candlelit dining room creates an authentic full-day culinary arc.

## Recommended Settings

- **Happy Wan:** 4x 5s I2V clips + lip-sync.
- **Seedance:** Multi-shot 20s with `@VOICE_REFERENCE` on 2.5+.
- **Kling:** `Bind Face Subject` + Omni Reference.

## Common Mistakes

- **Putting a blazing fire right next to the chef's face:** Keep embers softly blurred (`f/2.4`) in the background.

## Improvement Tips

- **Pass 2:** Add subtle wood-fire crackle foley in Shot 3 in post-production.

## Research References

- Chef Origin Multi-Location Hospitality Reels (Vimeo / VideoDatabase), Research Date: 2026-12-31, Observed technique: 4-stage market-to-table story; transformed into an original 20s chef reel.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

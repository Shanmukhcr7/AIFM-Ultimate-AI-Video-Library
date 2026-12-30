# ML-008: 20-Second Fashion Founder — Atelier to Runway Showroom Tour

Category: 47. Multi-Location Personalised Videos
Subcategory: Brand Founder Storytelling
Concept ID: ML-008
Target Audience: Fashion founders, D2C apparel brands, and creative directors
Recommended Platform: Instagram Reels / LinkedIn / YouTube Shorts
Duration: 20 seconds
Difficulty: Intermediate
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`, a fashion founder walks viewers through the journey of one garment across 4 spaces in 20 seconds—a sunlit Fabric Atelier (`0–5s`), a Pattern Cutting Table (`5–10s`), a Golden-Hour City Street (`10–15s`), and a Minimalist Concrete Showroom (`15–20s`).

## Creative Objective

Build deep brand trust and craftsmanship prestige for a clothing label in 20 seconds.

## Why This Concept Works

Taking buyers from raw fabric to street wearability to showroom finish in 20 seconds justifies premium apparel pricing visually.

## Visual Hook

At `0.00s`, `@PERSON_REFERENCE` stands beside hanging linen bolts in a bright atelier speaking immediately in `@VOICE_REFERENCE`.

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.
  - `@OUTFIT_REFERENCE` — Tailored sand linen blazer over crisp white tee.
  - `@VOICE_REFERENCE` — Authorized cloned voice.
  - `@LOCATION_REFERENCE` — 4 fashion spaces (Atelier, Cutting Table, City Street, Showroom).
  - **Do Not Inherit:** Do not inherit grey studio backdrops from `@PERSON_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16, 24fps natural motion
- 4 shots (`5s + 5s + 5s + 5s = 20s`) at 65mm portrait framing
- Continuous `@VOICE_REFERENCE` track

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — 3-panel 16:9 character sheet. Controls face, hair, and build only.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — 4 fashion spaces (Atelier, Cutting Table, City Street, Showroom).)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Tailored sand linen blazer over crisp white tee.)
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
Description: Sunlit Fabric Atelier — 65mm MCU beside draped linen bolts. HARD CUT.

Scene 2 (`5.00–10.00s`):
Duration: 5 seconds.
Description: Pattern Cutting Table — 65mm MCU beside tailor shears and kraft paper. HARD CUT.

Scene 3 (`10.00–15.00s`):
Duration: 5 seconds.
Description: Golden-Hour City Street — 65mm gimbal follow walking calmly. HARD CUT.

Scene 4 (`15.00–20.00s`):
Duration: 5 seconds.
Description: Minimalist Concrete Showroom — 65mm MCU beside sleek garment rack. `END STATE`: Confident founder smile through `20.00s`.

## Main Production Prompt

### A. Video Objective
Showcase brand craftsmanship from raw textile to showroom launch in 20 seconds using `@PERSON_REFERENCE` and `@VOICE_REFERENCE`.

### B. Visual Style
Photorealistic editorial fashion documentary, ARRI Alexa 35 aesthetic. Palette: sand linen (`#D8CBB8`), warm atelier oak (`#8E6A44`), and gallery concrete (`#B8B9BC`).

### C. Subject Description & Acting Task
One fashion founder (`@PERSON_REFERENCE`) in `@OUTFIT_REFERENCE` (sand linen blazer).
- **SCENE DIRECTION:** Proud, understated creative director sharing what makes the fabric special.
- **MOTIVE:** Distinguish true tailoring from fast fashion.
- **GOAL:** Make viewers appreciate the 4-stage craft.
- **OBSTACLE:** Viewers assume all blazers are identical.
- **TACTIC:** Speak with quiet pride and unhurried poise across all 4 locations.
- **Gaze & Blink Safety:** Warm engaged lens contact; natural blink cadence.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** `@PERSON_REFERENCE` centered in 65mm chest-up framing across all 4 spaces.
- **Prop Continuity:** Identical sand linen blazer and white tee across all 4 shots.

### E. Cinematography
65mm spherical portrait lens across all 4 locations. Hard editorial cuts at `5.00s`, `10.00s`, and `15.00s`.

### F. Lighting
Consistent soft frontal key exposure across all 4 locations (`5000K` atelier -> `4800K` table -> `3500K` golden street -> `5000K` showroom).

### G. Motion, Physics & Action Timing
- **Physics:** Sand linen blazer drapes naturally with crisp shoulder lines; fabric moves lightly during Shot 3 street walk.
- **0.00–5.00s — ATELIER:** *"Every piece starts with raw Belgian flax..."* HARD CUT.
- **5.00–10.00s — CUTTING TABLE:** *"...hand-cut for movement, never stiff..."* HARD CUT.
- **10.00–15.00s — CITY STREET:** *"...tested on real streets from morning to dusk..."* HARD CUT.
- **15.00–20.00s — SHOWROOM:** *"...before it ever reaches our rack. Collection drops Friday."* `END STATE`: Confident smile through `20.00s`.

### H. Audio
Continuous `@VOICE_REFERENCE` dialogue (`0.3–19.4s`) + subtle location room tone. No music, no subtitles.

### I. Ending
65mm showroom portrait smiling warmly beside sleek garment rack through `20.00s`.

### J. Negative Instructions & Continuity Lock
1. Identical `@PERSON_REFERENCE` face and sand linen blazer across all 4 locations.
2. Zero studio grey backdrop bleed and zero distorted background garments.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (4x 5s I2V clips + `@VOICE_REFERENCE` lip-sync)

[4x 5s 65mm I2V clips anchored on `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE`, excluding studio backdrop] Shot 1: Sunlit fabric atelier beside linen bolts. Shot 2: Pattern cutting table. Shot 3: Golden-hour city street walk. Shot 4: Minimalist concrete showroom beside garment rack, ending on a warm smile. Negative prompt: outfit change, facial morphing, deformed background garments, studio grey backdrop.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & `@VOICE_REFERENCE` workflows)

ACTIVE REFERENCES: `@PERSON_REFERENCE`; `@OUTFIT_REFERENCE` (sand linen blazer); `@VOICE_REFERENCE` (cloned voice).
[0.00–5.00s — SHOT 1 ATELIER] 65mm MCU: *"Every piece starts with raw Belgian flax..."* HARD CUT.
[5.00–10.00s — SHOT 2 TABLE] 65mm MCU: *"...hand-cut for movement, never stiff..."* HARD CUT.
[10.00–15.00s — SHOT 3 STREET] 65mm walk: *"...tested on real streets from morning to dusk..."* HARD CUT.
[15.00–20.00s — SHOT 4 SHOWROOM] 65mm MCU: *"...before it ever reaches our rack. Collection drops Friday."* END STATE: Smile through 20.00s.
AUDIO: Continuous `@VOICE_REFERENCE`. No music, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling Bind Face Subject + Omni Reference)

Lock `@PERSON_REFERENCE` (`Bind Face Subject`) and `@OUTFIT_REFERENCE` across 4 sequential 5s 65mm MCU clips: Fabric Atelier -> Cutting Table -> Golden Street -> Concrete Showroom, synced to `@VOICE_REFERENCE`.

## How to Generate

1. **Pre-generation preparation:** Prepare 3-panel `@PERSON_REFERENCE`, 4 location plates, and 20s `@VOICE_REFERENCE` audio.
2. **Reference images:** Attach `@PERSON_REFERENCE` + `@OUTFIT_REFERENCE` on all 4 shots.
3. **Initial image / last frame:** Keep eye-line height identical across all 4 starting keyframes.
4. **Main action & subject movement:** Keep movements poised and unhurried.
5. **Camera & lighting control:** Lock 65mm portrait scale across cuts.
6. **Continuity & iteration:** Add subtle launch date text in post-production.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Moving chronologically from raw fabric -> cutting -> street -> showroom tells a complete brand story in 20 seconds.

## Recommended Settings

- **Happy Wan:** 4x 5s I2V clips + lip-sync.
- **Seedance:** Multi-shot 20s with `@VOICE_REFERENCE` on 2.5+.
- **Kling:** `Bind Face Subject` + Omni Reference.

## Common Mistakes

- **Changing jackets in every location:** Confuses the viewer about which garment is being showcased.

## Improvement Tips

- **Pass 2:** Add subtle fabric-shears snip foley at `6.0s` in post.

## Research References

- Fashion Brand Origin Multi-Location Reels (Behance / VideoDatabase), Research Date: 2026-12-31, Observed technique: 4-stage production-to-showroom story; transformed into an original 20s fashion founder reel.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

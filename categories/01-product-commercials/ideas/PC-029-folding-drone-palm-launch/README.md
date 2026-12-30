# PC-029: Folding Carbon Mini-Drone — Palm Launch Over Misty Pine Ridge

Category: 01. AI Product Commercials
Subcategory: Aerial Camera Tech & Drones
Concept ID: PC-029
Target Audience: Drone brands, travel tech startups, and outdoor adventure marketers
Recommended Platform: YouTube Shorts / Instagram Reels
Duration: 15 seconds
Difficulty: Intermediate
Format: Multi-Shot
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a misty mountain overlook at sunrise, a palm-sized matte-carbon folding drone (`@PRODUCT_REFERENCE`) rests on an outstretched open palm (`0–4s`). Its four micro-propellers spin up smoothly, lifting the drone vertically off the palm (`4–8s`) before banking cleanly forward over sunlit pine ridges (`8–15s`).

## Creative Objective

Demonstrate ultra-compact portability, effortless palm-launch stability, and rugged mountain capability in 15 seconds.

## Why This Concept Works

Launching straight from an open hand into a vast misty alpine valley communicates "pocket-sized cinema power" faster than any spec sheet.

## Visual Hook

At `0.00–3.00s`, warm sunrise light catches `@PRODUCT_REFERENCE` resting calmly on an open hand above a sea of misty pine ridges.

## Required References

- **Active References & Priority:**
  - `@PRODUCT_REFERENCE` — Palm-sized matte-carbon quadcopter drone with front gimbal camera and folding arms. Controls body shell, gimbal lens, and 4 rotor arms only.
  - `@LOCATION_REFERENCE` — Misty alpine pine ridge overlook at golden sunrise.
  - **Do Not Inherit:** Do not inherit flat white e-commerce cutouts from `@PRODUCT_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16 or 16:9, 24fps natural motion
- 2 chained shots (`8s` palm spin-up & vertical lift + `7s` aerial chase behind banking drone)
- Raw production foley only (crisp quiet micro-rotor hum ramping smoothly, morning mountain wind)

## Production Assets Summary

- **Characters Required:** 0 human characters (product/environment-focused visual storytelling)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty alpine pine ridge overlook at golden sunrise.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Palm-sized matte-carbon quadcopter drone with front gimbal camera and folding arms. Controls body shell, gimbal lens, and 4 rotor arms only.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0.00–8.00s, Scene 2: 8.00–15.00s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (`0.00–8.00s`)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (`8.00–15.00s`)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (`0.00–8.00s`):
Duration: 8 seconds.
Description: 50mm eye-level MCU over an outstretched open hand; `@PRODUCT_REFERENCE`'s 4 rotors spin up into clean motion-blurred discs and lift vertically `40cm` off the palm with rock-steady hover. `END STATE`: Drone hovering cleanly in center frame. HARD CUT.

Scene 2 (`8.00–15.00s`):
Duration: 7 seconds.
Description: 35mm dynamic chase shot gliding smoothly behind `@PRODUCT_REFERENCE` as it banks gracefully forward over misty sunlit pine ridges. `END STATE`: Compact drone soaring cleanly into golden valley horizon.

## Main Production Prompt

### A. Video Objective
Showcase pocket-sized portability and rock-steady flight stability of a folding mini-drone in 15 seconds.

### B. Visual Style
Photorealistic outdoor tech commercial, ARRI Alexa 35 aesthetic. Palette: matte carbon (`#1D2024`), misty pine emerald (`#2A4236`), and warm golden sunrise (`#E8B064`).

### C. Subject Description & Acting Task
One palm-sized matte-carbon quadcopter drone (`@PRODUCT_REFERENCE`) resting open on a steady outstretched human palm (`0–4s`, cropped cleanly at wrist/sleeve—zero face needed), lifting smoothly into flight (`4–15s`).

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** Shot 1: Outstretched palm in lower-center foreground, vast misty pine valley blurred behind. Shot 2: Drone centered-midground banking forward over deep sunlit pine ridges.
- **Prop Continuity:** Exact same 4-arm quadcopter silhouette and front gimbal lens across both shots; zero extra rotors or morphing arms.

### E. Cinematography
Shot 1: 50mm eye-level MCU with subtle upward tilt following vertical liftoff. Shot 2: 35mm smooth aerial chase behind/beside the drone. Hard cut at `8.00s`.

### F. Lighting
Warm `3400K` low sunrise sun from camera-right-rear rim-lighting the matte-carbon shell, spinning rotor discs, and golden mountain mist.

### G. Motion, Physics & Action Timing
- **Physics:** Four rotors spin rapidly into crisp translucent motion-blurred discs; subtle air downwash stirs sleeve cuff slightly during liftoff; smooth aerodynamic pitch forward in Shot 2.
- **0.00–4.00s — THE SPIN-UP:** Drone rests calmly on steady open palm; rotors spin up smoothly (`2.0s`) into clean translucent discs. `END STATE`: Rotors at full hover speed.
- **4.00–8.00s — THE PALM LIFTOFF:** Drone rises vertically `40cm` off the palm with rock-steady hover while hand lowers cleanly out of frame. `END STATE`: Drone hovering steadily in sunrise rim light. HARD CUT.
- **8.00–15.00s — THE RIDGE FLIGHT:** 35mm chase follows behind `@PRODUCT_REFERENCE` as it pitches forward smoothly and glides out over the misty sunlit pine valley through `15.00s`. `END STATE`: Drone soaring into golden horizon.

### H. Audio
Raw production foley only: quiet, refined high-tech micro-rotor hum spinning up (`2.0–8.0s`), shifting into smooth wind-swept flight hum (`8–15s`) over faint mountain breeze. No music, no narrator, no subtitles.

### I. Ending
35mm aerial view following `@PRODUCT_REFERENCE` soaring gracefully over golden-lit misty pine ridges, held clean through `15.00s`.

### J. Negative Instructions & Continuity Lock
1. Rigid `@PRODUCT_REFERENCE` 4-arm quadcopter geometry—zero extra arms or bent rotors.
2. Natural 5-finger open palm in Shot 1 (`0–5s`).
3. Zero white studio cutout bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (2 chained I2V shots via `@PREVIOUS_SCENE_LAST_FRAME`)

[Shot 1 — 8s I2V] Anchor `@PRODUCT_REFERENCE` (palm-sized matte-carbon folding drone) resting on an open outstretched hand above a misty pine mountain valley at sunrise (`@LOCATION_REFERENCE`); exclude white studio background. `0–4s`: Four micro-rotors spin up into clean translucent motion-blurred discs. `4–8s`: The drone lifts vertically off the steady palm with rock-steady hover as the hand lowers out of frame. Negative prompt: deformed fingers, extra drone arms, bent propellers, wobbling crash, white studio background. [Shot 2 — 7s I2V] 35mm aerial chase behind the drone banking smoothly forward over sunlit misty pine ridges.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & audio-visual workflows)

ACTIVE REFERENCES: `@PRODUCT_REFERENCE` (palm-sized matte-carbon quadcopter drone); `@LOCATION_REFERENCE` (misty alpine pine ridge at sunrise `#E8B064` / `#2A4236`).
[0.00–8.00s — SHOT 1 PALM LIFTOFF] 50mm MCU over outstretched open palm: `@PRODUCT_REFERENCE`'s 4 rotors spin up into translucent discs and lift vertically off the palm into rock-steady hover. END STATE: Hovering drone. HARD CUT.
[8.00–15.00s — SHOT 2 RIDGE FLIGHT] 35mm chase gliding behind `@PRODUCT_REFERENCE` as it banks forward over sunlit misty pine ridges through 15.00s.
AUDIO (RAW FOLEY ONLY): Quiet micro-rotor spin-up hum (2–8s) and smooth mountain flight breeze (8–15s). No music, no narrator, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling 1.6 / 2.x I2V & Omni Reference workflows)

Anchor `@PRODUCT_REFERENCE` via Omni Reference resting on an open palm over a misty sunrise valley. Shot 1 (0–8s): 50mm MCU as rotors spin up into motion-blurred discs and lift vertically into steady hover. Shot 2 (8–15s): 35mm aerial chase behind the drone banking smoothly forward over sunlit pine ridges. Keep 4-arm quadcopter geometry rigid.

## How to Generate

1. **Pre-generation preparation:** Prepare 1080p keyframes for Shot 1 (Drone on open palm) and Shot 2 (Drone over misty pines).
2. **Reference images:** Upload keyframe + `@PRODUCT_REFERENCE`.
3. **Initial image / last frame:** Keep drone unfolded in Shot 1 starting keyframe so arm-unfolding doesn't distort.
4. **Main action & subject movement:** Keep palm stationary during liftoff; animate rotors and vertical rise.
5. **Camera & lighting control:** Use `3400K` sunrise rim light behind the drone for crisp separation against mist.
6. **Continuity & iteration:** If propellers look frozen, explicitly add *"fast spinning translucent motion-blurred rotor discs"*.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Starting with the drone *already unfolded* on the palm avoids complex hinge-unfolding artifacts while still delivering the iconic palm-launch hook.

## Recommended Settings

- **Happy Wan:** 2 chained I2V clips (8s + 7s).
- **Seedance:** Multi-shot 15s on 2.5+.
- **Kling:** 2 sequential I2V clips with Omni Reference.

## Common Mistakes

- **Prompting "drone unfolds from pocket and launches in 5 seconds":** Too many mechanical transformations for one clip.

## Improvement Tips

- **Pass 2:** Add *"subtle golden sunrise mist drifting through the pine treetops below"* in Shot 2.

## Research References

- Compact drone palm-launch adventure commercials (YouTube / Vimeo aerial tech spots), Research Date: 2026-12-31, Observed technique: Open-palm hover liftoff cutting to misty ridge chase; transformed into an original 15s mini-drone spot.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

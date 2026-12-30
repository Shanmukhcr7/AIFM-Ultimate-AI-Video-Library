# PC-011: Single-Origin Dark Chocolate — Crisp Tempered Snap & Cocoa Burst

Category: 01. AI Product Commercials
Subcategory: Gourmet Confectionery
Concept ID: PC-011
Target Audience: Artisanal chocolatiers, D2C gourmet brands, and food commercial directors
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts
Duration: 10 seconds
Difficulty: Intermediate
Format: Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A thick square of 75% single-origin dark chocolate (`@PRODUCT_REFERENCE`) is snapped cleanly in half in 120fps slow motion over dark slate, releasing a delicate, backlit cloud of fine cocoa dust and tiny crisp chocolate shards.

## Creative Objective

Prove authentic tempered snap, rich cocoa density, and artisanal indulgence in 10 seconds of pure tactile macro.

## Why This Concept Works

A sharp chocolate snap in slow motion triggers immediate audio-visual ASMR—viewers can practically hear the crisp break and taste the rich cocoa dust.

## Visual Hook

At `0.00–2.50s`, two clean thumbs press against a thick scored dark chocolate bar over dark slate, snapping it crisply apart at `2.00s` into a sunlit puff of cocoa dust.

## Required References

- **Active References & Priority:**
  - `@PRODUCT_REFERENCE` — Thick scored 75% dark chocolate bar with subtle embossed geometric pattern. Controls bar thickness, satin sheen, and geometric score lines only.
  - `@LOCATION_REFERENCE` — Dark slate tabletop dusted lightly with raw cocoa powder.
  - **Do Not Inherit:** Do not inherit wrapper graphics or white studio backgrounds from `@PRODUCT_REFERENCE`.

## Expected Production Requirements

- Aspect ratio: 9:16 or 16:9, 120fps slow-motion snap feel
- Single 10-second macro close-up clip
- Raw production foley only (crisp dry tempered chocolate snap at `2.0s`, delicate shard clink on slate)

## Production Assets Summary

- **Characters Required:** 0 human characters (product/environment-focused visual storytelling)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark slate tabletop dusted lightly with raw cocoa powder.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Thick scored 75% dark chocolate bar with subtle embossed geometric pattern. Controls bar thickness, satin sheen, and geometric score lines only.)
- **Total Scenes Required:** 1 scene(s) (Scene 1: 0.00–10.00s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (`0.00–10.00s`)](prompts/scenes/scene-01.md)

## Scene Breakdown

Scene 1 (`0.00–10.00s`):
Duration: 10 seconds.
Description: 90mm macro close-up (`0.00–2.50s` thumbs apply gentle pressure and snap bar cleanly in half; `2.50–7.00s` two halves part slowly revealing crisp matte interior fracture while fine cocoa dust floats through warm backlight; `7.00–10.00s` hands lower halves gently onto slate). `END STATE`: Two snapped chocolate halves resting on cocoa-dusted slate.

## Main Production Prompt

### A. Video Objective
Communicate crisp tempered quality and rich artisanal cocoa flavor in a 10-second macro confectionery spot.

### B. Visual Style
Photorealistic luxury confectionery commercial, ARRI Alexa 35 120fps aesthetic, rich warm-dark tones. Palette: deep 75% cacao (`#23140E`), warm dusted cocoa (`#593424`), dark slate (`#17191B`), and warm golden rim light (`#D9A15B`).

### C. Subject Description & Acting Task
One thick 75% dark chocolate bar (`@PRODUCT_REFERENCE`) held cleanly by the outer edges by two natural thumbs/index fingers (clean manicures, zero jewellery), snapping cleanly along the center score line.

### D. Environment, Physical Geography & Prop Continuity
- **Physical Geography:** Chocolate bar centered `10cm` above a dark slate tabletop lightly dusted with cocoa; dark moody kitchen background out of focus.
- **Prop Continuity:** One intact bar (`0–2s`) splitting cleanly into exactly two crisp halves (`2–10s`) with tiny natural crumbs falling onto the slate below.

### E. Cinematography
90mm macro lens at 15-degree angle, shallow depth of field (`f/3.5`) keeping the fracture line and floating cocoa dust razor-sharp. Subtle 8% push-in during the snap. Zero shake, zero digital zoom.

### F. Lighting
Warm `3300K` directional backlight from camera-right-rear to illuminate the airborne cocoa dust burst and crisp fracture texture, balanced by soft cool fill on the satin chocolate face and dark negative fill below.

### G. Motion, Physics & Action Timing
- **Physics:** Rigid, brittle tempered chocolate snaps cleanly along a sharp crystalline fracture line (never bending like soft rubber); fine dry cocoa powder particles disperse gently in air currents; tiny shards fall under gravity onto slate.
- **0.00–2.50s — THE SNAP:** Thumbs apply subtle pressure and snap `@PRODUCT_REFERENCE` cleanly at `2.00s` in 120fps slow motion, releasing a delicate backlit puff of cocoa dust and tiny shards. `END STATE`: Two halves just parted (`2cm` gap).
- **2.50–7.00s — THE FRACTURE REVEAL:** Hands slowly tilt the two fractured edges slightly toward camera (`8%` push-in) showing crisp crystalline cocoa texture as fine dust floats in warm backlight. `END STATE`: Sharp fracture detail centered.
- **7.00–10.00s — THE SETTLE:** Hands rest the two snapped halves gently onto the cocoa-dusted slate and exit frame cleanly through `10.00s`. `END STATE`: Two crisp halves on dark slate.

### H. Audio
Raw production foley only: crisp, dry, resonant tempered chocolate snap at `2.00s`, faint delicate shard tap on slate at `3.5s`, quiet studio room tone. No music, no narrator, no subtitles.

### I. Ending
Two crisp snapped halves of `@PRODUCT_REFERENCE` resting on cocoa-dusted dark slate with warm rim light catching the fractured edges, held steady at `10.00s`.

### J. Negative Instructions & Continuity Lock
1. Rigid brittle chocolate physics—zero rubbery bending before breaking.
2. Natural 5-finger hand anatomy holding only the outer edges (no extra fingers).
3. Zero melting drips or plastic gloss; zero white studio background bleed.

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (Wan 2.1 / Wan 2.2 I2V workflows)

Animate the starting 90mm macro keyframe of two clean hands holding `@PRODUCT_REFERENCE` (thick 75% dark chocolate bar) above cocoa-dusted dark slate; exclude white studio background. `0–2.5s`: Thumbs apply pressure and snap the brittle chocolate cleanly along its center score line in 120fps slow motion, releasing a delicate backlit puff of fine cocoa dust in warm `3300K` rear-right light. `2.5–7s`: Hands part and tilt the two halves slightly to reveal the crisp crystalline fracture texture with an 8% macro push-in. `7–10s`: Hands place the two halves gently onto the slate and exit frame. Negative prompt: rubbery bending chocolate, deformed fingers, extra thumbs, melted goo, flickering dust.

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ & audio-visual workflows)

ACTIVE REFERENCES: `@PRODUCT_REFERENCE` (thick scored 75% dark chocolate bar); `@LOCATION_REFERENCE` (cocoa-dusted dark slate `#17191B`).
[0.00–10.00s — 120fps MACRO SNAP] 90mm macro lens with warm `3300K` backlight. [0.00–2.50s] Clean thumbs snap `@PRODUCT_REFERENCE` briskly along its center line at 2.00s, releasing a backlit puff of fine cocoa dust and tiny shards. [2.50–7.00s] Hands tilt the crisp crystalline fracture edges toward lens with an 8% push-in. [7.00–10.00s] Hands set the two halves onto dark slate and exit cleanly.
AUDIO (RAW FOLEY ONLY): Crisp dry chocolate snap at 2.00s, tiny shard clink on slate. No music, no narrator, no subtitles.

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling 1.6 / 2.x I2V & Omni Reference workflows)

Anchor `@PRODUCT_REFERENCE` via Omni Reference held above cocoa-dusted dark slate. Execute a 90mm macro 120fps slow-motion snap: clean thumbs break the brittle chocolate bar crisply in half (`2.0s`), releasing a backlit puff of cocoa dust, tilt the fractured edges briefly toward camera (`2.5–7s`), and rest both halves gently onto the slate (`7–10s`). Keep chocolate rigid (never rubbery) and hand anatomy natural.

## How to Generate

1. **Pre-generation preparation:** Generate a 1080p macro keyframe of hands holding `@PRODUCT_REFERENCE` over cocoa-dusted slate (`@LOCATION_REFERENCE`).
2. **Reference images:** Upload keyframe + `@PRODUCT_REFERENCE`.
3. **Initial image / last frame:** Starting keyframe locks bar thickness and hand placement.
4. **Main action & subject movement:** Explicitly describe *"brittle rigid chocolate"* so it snaps rather than bends.
5. **Camera & lighting control:** Use `3300K` rear backlight so cocoa dust particles glow cleanly.
6. **Continuity & iteration:** If fingers look awkward, crop tighter on just the thumb-and-index pinch at the outer bar edges.

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** Specifying *"brittle crystalline fracture"* and `3300K` rear-right backlighting turns a simple snap into a sensory ASMR commercial.

## Recommended Settings

- **Happy Wan:** I2V 720p/1080p, 10s (or 2x 5s chained).
- **Seedance:** I2V 10s with raw snap foley on 2.5+.
- **Kling:** I2V 10s with Omni Reference lock.

## Common Mistakes

- **Prompting "chocolate breaking" without "brittle/rigid":** AI often bends the bar like taffy before tearing.

## Improvement Tips

- **Pass 2:** Add *"tiny crisp chocolate crumbs resting on the slate beside the snapped halves"* in the ending beat.

## Research References

- Macro confectionery snap & backlit powder burst cinematography (Vimeo / Howlett Photo food guides), Research Date: 2026-12-31, Observed technique: 120fps brittle fracture with rear-lit dry cocoa dust; transformed into an original 10s dark chocolate commercial.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

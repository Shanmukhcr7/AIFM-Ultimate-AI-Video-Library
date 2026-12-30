# AI-052: The AI Acoustic Guitarist Capo Chord-Voicing Trick

Category: AI Influencer Content
Subcategory: Music & Instrument Personas
Concept ID: AI-052
Target Audience: Beginner guitarists, bedroom songwriters, and acoustic cover creators aged 16–38
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI acoustic-guitarist persona (`@PERSON_REFERENCE`) sits in a warm-lit wooden music nook holding a matte-mahogany acoustic guitar (`@PRODUCT_REFERENCE`) resting calmly across their lap (no rapid strumming blur), sharing a 15-second songwriting secret: clamping a capo on fret 2 turns basic open shapes into richer, sparkling voicings.

## Creative Objective

Establish an authentic, inspiring AI guitar-teacher persona (`@PERSON_REFERENCE`) with warm acoustic-studio lighting and clean instrument geometry.

## Why This Concept Works

Beginner guitarists immediately save easy capo hacks that make simple 3-chord songs sound pro. Keeping the guitar resting steady across the lap avoids fast strumming-hand motion blur.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the wooden neck/capo area of `@PRODUCT_REFERENCE` lightly once while saying: "If your acoustic chords sound muddy and basic every time you play, stop playing open C and put a capo on fret two."

## Required References

- `@PERSON_REFERENCE`: Warm, approachable 26-year-old acoustic musician with relaxed shoulder-length dark hair and expressive eyes.
- `@VOICE_REFERENCE`: Warm, encouraging musician-teacher voice sample.
- `@PRODUCT_REFERENCE`: Matte-mahogany acoustic guitar with a sleek matte-black spring capo clamped cleanly at fret 2
- `@OUTFIT_REFERENCE`: Soft washed-olive Henley long-sleeve shirt with sleeves pushed to mid-forearm and dark slim jeans.
- `@LOCATION_REFERENCE`: Warm timber-lined bedroom music nook with soft-focus cream plaster wall and a warm amber floor lamp at frame-left.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Warm, approachable 26-year-old acoustic musician with relaxed shoulder-length dark hair and expressive eyes)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm timber-lined bedroom music nook with soft-focus cream plaster wall and a warm amber floor lamp at frame-left)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-mahogany acoustic guitar with a sleek matte-black spring capo clamped cleanly at fret 2); `@OUTFIT_REFERENCE` (Soft washed-olive Henley long-sleeve shirt with sleeves pushed to mid-forearm and dark slim jeans)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot seated in the music nook. `@PERSON_REFERENCE` cradles `@PRODUCT_REFERENCE` calmly across their lap, tapping the fret-2 capo lightly once and delivering the muddy-chords hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smiles warmly and delivers the brighter-voicing songwriting payoff.

## Main Production Prompt

### A. Video Objective
Establish an authentic, inspiring AI guitar-teacher persona (`@PERSON_REFERENCE`) with warm acoustic-studio lighting and clean instrument geometry.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Warm, approachable 26-year-old acoustic musician with relaxed shoulder-length dark hair and expressive eyes) wearing `@OUTFIT_REFERENCE` (Soft washed-olive Henley long-sleeve shirt with sleeves pushed to mid-forearm and dark slim jeans). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Warm timber-lined bedroom music nook with soft-focus cream plaster wall and a warm amber floor lamp at frame-left. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.2 shallow depth of field.

### F. Lighting
Soft morning window daylight from camera-left balanced by a warm 2700K amber floor lamp rim light from behind.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot seated in the music nook. `@PERSON_REFERENCE` cradles `@PRODUCT_REFERENCE` calmly across their lap, tapping the fret-2 capo lightly once and delivering the muddy-chords hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smiles warmly and delivers the brighter-voicing songwriting payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your acoustic chords sound muddy and basic every time you play, stop playing open C and put a capo on fret two. Instant sparkle, zero extra finger stretch." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, guitar tuning pegs multiplying, guitar neck bending, capo sliding mid-shot, rapid strumming blur, or lip-sync drift.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with `@PERSON_REFERENCE`, `@OUTFIT_REFERENCE`, and `@LOCATION_REFERENCE`.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/`, anchoring Scene 2 to `@PREVIOUS_SCENE_LAST_FRAME`.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with face/subject binding to `@PERSON_REFERENCE`.

## How to Generate

1. Generate `@PERSON_REFERENCE` using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate `@LOCATION_REFERENCE` using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as `@PREVIOUS_SCENE_LAST_FRAME`, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** `[CHARACTER SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [ACTING TACTIC] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking character and location plates before video generation prevents identity drift and background warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 15s (2 x 7.5–8s scenes)
- **Camera Motion:** Locked tripod
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` across weekly episodes for instant audience recognition.
- Add clean captions in post-production without burning text into the AI video.

## Research References

- Observed Format: Educational creator & niche-authority short-form reels on TikTok, Instagram Reels, and YouTube Shorts (Researched 2026-12-30; original concept adapted for `@PERSON_REFERENCE`).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

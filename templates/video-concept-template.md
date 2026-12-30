# <CONCEPT_ID>: <Concept Title>

Category: <NN. Category Name>
Subcategory: <Subcategory>
Concept ID: <CONCEPT_ID>
Target Audience: <Target Audience>
Recommended Platform: <YouTube Shorts / Instagram Reels / TikTok / YouTube / LinkedIn / Commercial Broadcast>
Duration: <5 / 8 / 10 / 15 / 20 / 30 / 45 / 60> seconds
Difficulty: <Beginner / Intermediate / Advanced>
Format: <Text-to-Video / Image-to-Video / Reference-to-Video / First-Last-Frame / Multi-Shot>
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

<Concise 2-4 sentence summary of the original creative concept and visual hook.>

## Creative Objective

<What the video is intended to communicate or achieve.>

## Why This Concept Works

<Explain the visual hook (first 2-3 seconds), storytelling psychology, and commercial/artistic objective.>

## Visual Hook

<Exact opening 1-3 second visual/action that stops the scroll.>

## Required References

- **Active References & Priority:**
  - `@PERSON_REFERENCE` / `@PRODUCT_REFERENCE` / `@LOCATION_REFERENCE` / `@PREVIOUS_SCENE_LAST_FRAME`
  - **Do Not Inherit:** <Explicitly list what NOT to copy from reference sheets—e.g., studio grey backgrounds, panel divisions, reference poses.>

## Expected Production Requirements

- <Aspect ratio, resolution target, 24fps/120fps feel, keyframe prep, raw production sound vs. external audio requirements>

## Scene Breakdown

Scene 1 (`0.00–X.XXs`):
Duration: <X> seconds.
Description: <Shot framing, lens focal length, action, camera movement, and `END STATE`.>

## Main Production Prompt

### A. Video Objective
<What the video communicates.>

### B. Visual Style
<Photorealistic/stylised, commercial/cinematic, art direction, colour palette (with HEX codes if locked), 24fps/180-degree shutter feel, subtle organic grain.>

### C. Subject Description & Acting Task
<Main subject, reference priority, clothing, physical build. For characters, include: `SCENE DIRECTION`, `MOTIVE`, `GOAL`, `OBSTACLE`, `TACTIC`, and `Gaze/Blink Safety`.>

### D. Environment, Physical Geography & Prop Continuity
<Location lock, fixed spatial positions (`LEFT`, `RIGHT`, `FAR CENTRE`, `NEAR SIDE`), exact prop count and stationary rules.>

### E. Cinematography
<Exact lens focal lengths (`28mm`, `50mm`, `65–85mm`, `85mm macro`), camera height, deliberate movements, hard editorial cuts.>

### F. Lighting
<Key light, fill light, rim light, natural/practical light, shadow quality, reflections, direction, consistency.>

### G. Motion, Physics & Action Timing
<Material/body physics (weight, fabric, liquid, facial muscles) + timestamped second-by-second shot list (`0.00–X.XXs — SHOT 1`) with `END STATE` before each cut.>

### H. Audio
<Raw production room tone, foley, SFX, exact dialogue timestamps, and explicit negative audio rules (e.g., "No music. No narrator. No subtitles.").>

### I. Ending
<Final frame, product/brand/subject positioning, final visual composition, hold duration.>

### J. Negative Instructions & Continuity Lock
<Numbered invariants for the full timeline: exact character/prop counts, no facial blending, no extra hands, no impossible camera moves, no CGI appearance.>

## Happy Wan Prompt

> **Compatibility:** Optimised but untested (Wan 2.1 / Wan 2.2 I2V & T2V workflows)

<Model-adapted prompt for Happy Wan preserving reference anchoring, physics, camera, and targeted negative prompt.>

## Seedance Prompt

> **Compatibility:** Optimised but untested (Seedance 2.0 / 2.5+ multi-shot & audio-visual workflows)

<Model-adapted prompt for Seedance leveraging timestamped `[Shot X]` hard cuts, `END STATE` continuity, `@` reference locks, and synchronized `Audio:` cues.>

## Kling Prompt

> **Compatibility:** Optimised but untested (Kling 1.6 / 2.x Reference, Motion Control & Start/End Frame workflows)

<Model-adapted prompt for Kling leveraging `Bind Face Subject`, Omni Reference, Start/End Frame interpolation, and physical motion control.>

## How to Generate

1. **Pre-generation preparation:** <What to prepare (including 3-panel character sheets or location sheets if needed)>
2. **Reference images:** <Which references to upload and priority order>
3. **Initial image / last frame:** <Whether a starting keyframe or `@PREVIOUS_SCENE_LAST_FRAME` is needed>
4. **Main action & subject movement:** <How to phrase and control motion and acting beats>
5. **Camera & lighting control:** <How to keep lens, geography, and light consistent>
6. **Continuity & iteration:** <How to refine generation 2 and 3>

## Prompt Engineering Breakdown

- **Reusable Formula:** `[REFERENCE PRIORITY] + [GEOGRAPHY] + [ACTING/PHYSICS] + [CAMERA/LIGHTING] + [TIMESTAMPED ACTION + END STATE] + [RAW AUDIO] + [CONTINUITY LOCK]`
- **Why these instructions work:** <Explain key choices and what users can safely customize without breaking the direction.>

## Recommended Settings

- <Only verified workflow settings or clearly marked version-dependent guidance; never invent unsupported parameters.>

## Common Mistakes

- <Common failure mode 1 and how to avoid it.>
- <Common failure mode 2 and how to avoid it.>

## Improvement Tips

- <Pass 2 refinement tip.>
- <Pass 3 polish tip.>

## Research References

- <Source title / platform, URL, Research Date: YYYY-MM-DD, Observed technique & original transformation>

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# AI-079: The Virtual Camping Cook Cast-Iron Skillet Seasoning

Category: AI Influencer Content
Subcategory: Outdoor & Culinary Personas
Concept ID: AI-079
Target Audience: Campers, van-lifers, and cast-iron cooks aged 22–55
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI camp-cook persona (`@PERSON_REFERENCE`) stands at a quiet wooden picnic table in open pine daylight (`@LOCATION_REFERENCE`, zero campfire smoke), holding a clean, seasoned matte-black 10-inch cast-iron skillet (`@PRODUCT_REFERENCE`) by its handle at chest-right while sharing why soaking cast iron in soapy sink water ruins the pan—and how coarse salt + oil cleans it in 30 seconds.

## Creative Objective

Establish rugged, practical outdoor-cooking authority for `@PERSON_REFERENCE` with clean skillet geometry.

## Why This Concept Works

Cast-iron care debates always spark huge comments. Keeping the skillet cool, dry, and smoke-free at chest-right preserves its matte patina cleanly.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the thick rim of `@PRODUCT_REFERENCE` lightly once with one knuckle while saying: "Never leave your cast-iron skillet soaking in soapy water overnight—you're stripping years of seasoning."

## Required References

- `@PERSON_REFERENCE`: Warm, rugged 33-year-old outdoor camp cook with neat beard and friendly outdoorsy smile.
- `@VOICE_REFERENCE`: Warm, grounded outdoor-cook voice sample.
- `@PRODUCT_REFERENCE`: Clean, seasoned matte-black 10-inch cast-iron skillet held steadily by its handle
- `@OUTFIT_REFERENCE`: Soft forest-green flannel overshirt over a heather-grey tee.
- `@LOCATION_REFERENCE`: Quiet sunlit pine-clearing wooden picnic bench with still forest trees softly blurred behind (zero smoke).

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Warm, rugged 33-year-old outdoor camp cook with neat beard and friendly outdoorsy smile)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet sunlit pine-clearing wooden picnic bench with still forest trees softly blurred behind (zero smoke))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clean, seasoned matte-black 10-inch cast-iron skillet held steadily by its handle); `@OUTFIT_REFERENCE` (Soft forest-green flannel overshirt over a heather-grey tee)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot at the picnic bench. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steadily at chest-right, tapping the rim lightly once while delivering the soapy-soak hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the skillet steady and delivers the coarse-salt-and-thin-oil payoff.

## Main Production Prompt

### A. Video Objective
Establish rugged, practical outdoor-cooking authority for `@PERSON_REFERENCE` with clean skillet geometry.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Warm, rugged 33-year-old outdoor camp cook with neat beard and friendly outdoorsy smile) wearing `@OUTFIT_REFERENCE` (Soft forest-green flannel overshirt over a heather-grey tee). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Quiet sunlit pine-clearing wooden picnic bench with still forest trees softly blurred behind (zero smoke). Fixed spatial positions throughout.

### E. Cinematography
Eye-level 35mm equivalent lens on a locked tripod, f/2.4 forest bokeh.

### F. Lighting
Bright open-shade morning daylight from camera-left highlighting the seasoned cast-iron sheen.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot at the picnic bench. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steadily at chest-right, tapping the rim lightly once while delivering the soapy-soak hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the skillet steady and delivers the coarse-salt-and-thin-oil payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "Never leave your cast-iron skillet soaking in soapy water overnight—you're stripping years of seasoning. Scrub warm with coarse salt, wipe dry, and rub one drop of oil." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, campfire smoke or flames spawning, skillet warping, distorted fingers, or lip-sync drift.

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

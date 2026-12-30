# AI-082: The Virtual Leathercraft Maker Saddle-Stitch Tip

Category: AI Influencer Content
Subcategory: DIY & Craft Personas
Concept ID: AI-082
Target Audience: Leathercraft hobbyists, makers, and heritage-goods fans aged 24–55
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI leathercraft-artisan persona (`@PERSON_REFERENCE`) stands in a warm leather workshop holding a finished hand-stitched chestnut vegetable-tanned cardholder (`@PRODUCT_REFERENCE`) at chest-right, explaining why a two-needle hand saddle stitch never unravels even if one thread snaps—unlike machine lockstitches.

## Creative Objective

Build heritage-craft storytelling prestige for `@PERSON_REFERENCE` with rich leather grain.

## Why This Concept Works

Heritage craft explanations fascinate both makers and luxury buyers. Holding the finished stitched cardholder steadily avoids sharp awl or tangled waxed-thread artifacts.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` lightly traces the neat cream saddle stitching along `@PRODUCT_REFERENCE` once while saying: "This is why a hand-stitched leather wallet outlives a machine-sewn one by twenty years."

## Required References

- `@PERSON_REFERENCE`: Artisan, grounded 35-year-old leatherworker with neat beard and warm maker pride.
- `@VOICE_REFERENCE`: Warm, grounded artisan voice sample.
- `@PRODUCT_REFERENCE`: Compact hand-stitched chestnut vegetable-tanned leather cardholder with crisp cream saddle-stitch line
- `@OUTFIT_REFERENCE`: Heavyweight indigo canvas work apron over a cream Henley shirt.
- `@LOCATION_REFERENCE`: Warm sunlit leathercraft workshop with soft-focus oak workbench behind (zero sharp blades or loose threads).

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Artisan, grounded 35-year-old leatherworker with neat beard and warm maker pride)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit leathercraft workshop with soft-focus oak workbench behind (zero sharp blades or loose threads))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact hand-stitched chestnut vegetable-tanned leather cardholder with crisp cream saddle-stitch line); `@OUTFIT_REFERENCE` (Heavyweight indigo canvas work apron over a cream Henley shirt)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the workshop. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steadily at chest-right, tracing the stitch line once while delivering the 20-year-wallet hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the cardholder steady and delivers the independent-figure-eight-lock payoff.

## Main Production Prompt

### A. Video Objective
Build heritage-craft storytelling prestige for `@PERSON_REFERENCE` with rich leather grain.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Artisan, grounded 35-year-old leatherworker with neat beard and warm maker pride) wearing `@OUTFIT_REFERENCE` (Heavyweight indigo canvas work apron over a cream Henley shirt). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit leathercraft workshop with soft-focus oak workbench behind (zero sharp blades or loose threads). Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 workshop bokeh.

### F. Lighting
Warm morning window daylight from camera-left highlighting the chestnut leather grain.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the workshop. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steadily at chest-right, tracing the stitch line once while delivering the 20-year-wallet hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the cardholder steady and delivers the independent-figure-eight-lock payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "This is why a hand-stitched leather wallet outlives a machine-sewn one by twenty years. Each saddle stitch locks independently—even if one loop wears through, the seam holds." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, sharp awls or needles spawning, loose waxed threads dangling, distorted fingers, or lip-sync drift.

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

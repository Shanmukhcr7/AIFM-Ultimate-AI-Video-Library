# AI-053: The Virtual Skincare Minimalist Barrier-Repair Night Cream

Category: AI Influencer Content
Subcategory: Beauty & Skincare Personas
Concept ID: AI-053
Target Audience: Sensitive-skin shoppers and retinoid users aged 20–45 dealing with winter dryness
Recommended Platform: TikTok / Instagram Reels / Pinterest Watch (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI skincare-minimalist persona (`@PERSON_REFERENCE`) stands in a bright, mirror-free tiled bathroom holding a heavy frosted-glass ceramide night cream jar (`@PRODUCT_REFERENCE`, lid closed) at chest-right, explaining why layering five exfoliating toners wrecks your moisture barrier when one bland ceramide cream fixes flaking overnight.

## Creative Objective

Reinforce calm, science-grounded skincare authority for `@PERSON_REFERENCE` with natural skin-pore realism.

## Why This Concept Works

Skin-barrier repair is one of the highest-saving beauty topics. Keeping the jar closed at chest-right avoids wet cream smears on fingers while keeping skin texture authentic.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the matte cream lid of `@PRODUCT_REFERENCE` lightly once while saying: "If your cheeks sting every time you wash your face, put down the exfoliating acids tonight."

## Required References

- `@PERSON_REFERENCE`: Calm, radiant 29-year-old skincare creator with healthy natural-textured skin and neat low bun.
- `@VOICE_REFERENCE`: Calm, reassuring skincare-educator voice sample.
- `@PRODUCT_REFERENCE`: Heavy frosted-glass ceramide night cream jar with matte cream screw-top lid closed cleanly
- `@OUTFIT_REFERENCE`: Softoatmeal-cream ribbed loungewear crewneck top and tailored cotton lounge trousers.
- `@LOCATION_REFERENCE`: Bright, clutter-free modern bathroom with warm-white matte subway tile behind and no mirror behind the head.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Calm, radiant 29-year-old skincare creator with healthy natural-textured skin and neat low bun)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, clutter-free modern bathroom with warm-white matte subway tile behind and no mirror behind the head)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavy frosted-glass ceramide night cream jar with matte cream screw-top lid closed cleanly); `@OUTFIT_REFERENCE` (Softoatmeal-cream ribbed loungewear crewneck top and tailored cotton lounge trousers)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the sunlit bathroom. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steadily at chest-right, tapping the closed lid lightly once while delivering the stinging-cheeks hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the jar steady and delivers the two-week ceramide-barrier reset payoff.

## Main Production Prompt

### A. Video Objective
Reinforce calm, science-grounded skincare authority for `@PERSON_REFERENCE` with natural skin-pore realism.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Calm, radiant 29-year-old skincare creator with healthy natural-textured skin and neat low bun) wearing `@OUTFIT_REFERENCE` (Softoatmeal-cream ribbed loungewear crewneck top and tailored cotton lounge trousers). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright, clutter-free modern bathroom with warm-white matte subway tile behind and no mirror behind the head. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, sharp focus on natural skin pores and frosted glass.

### F. Lighting
Soft diffused morning daylight from a frosted window at camera-left with warm tile bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the sunlit bathroom. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steadily at chest-right, tapping the closed lid lightly once while delivering the stinging-cheeks hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the jar steady and delivers the two-week ceramide-barrier reset payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your cheeks sting every time you wash your face, put down the exfoliating acids tonight. Two weeks of cleanser, ceramide cream, and sunscreen—nothing else." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, plastic over-smoothed skin, jar lid unscrewing mid-sentence, mirror reflections behind the head, or lip-sync drift.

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

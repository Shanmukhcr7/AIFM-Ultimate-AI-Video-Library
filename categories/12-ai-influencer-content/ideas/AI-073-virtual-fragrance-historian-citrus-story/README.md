# AI-073: The Virtual Fragrance Historian Bergamot Top-Note Story

Category: AI Influencer Content
Subcategory: Luxury & Fragrance Personas
Concept ID: AI-073
Target Audience: Perfume collectors and luxury-storytelling fans aged 22–50
Recommended Platform: Instagram Reels / TikTok / Pinterest Watch (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI fragrance-historian persona (`@PERSON_REFERENCE`) stands in a sunlit apothecary-style study holding a classic fluted clear-glass eau de cologne bottle (`@PRODUCT_REFERENCE`, capped) at chest-right, explaining why real Calabrian bergamot vanishes in 20 minutes—and why perfumers pair it with cedarwood to make it last.

## Creative Objective

Build cultural storytelling prestige for `@PERSON_REFERENCE` in the niche fragrance community.

## Why This Concept Works

Fragrance lovers crave the 'why' behind scent chemistry. Holding the capped fluted glass bottle in sunlit daylight makes the glass sparkle without spray-mist artifacts.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the brass collar of `@PRODUCT_REFERENCE` lightly once while saying: "Ever wonder why your favorite fresh citrus cologne smells incredible for twenty minutes and then disappears?"

## Required References

- `@PERSON_REFERENCE`: Cultured, expressive 30-year-old fragrance historian with sleek bob hairstyle and warm eyes.
- `@VOICE_REFERENCE`: Warm, cultured storyteller voice sample.
- `@PRODUCT_REFERENCE`: Classic fluted clear-glass cologne bottle filled with pale-gold perfume and capped cleanly with a brushed-brass cap
- `@OUTFIT_REFERENCE`: Soft cream silk-blend collared blouse with subtle gold stud earrings.
- `@LOCATION_REFERENCE`: Sunlit minimalist apothecary study with soft-focus limestone wall behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Cultured, expressive 30-year-old fragrance historian with sleek bob hairstyle and warm eyes)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist apothecary study with soft-focus limestone wall behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Classic fluted clear-glass cologne bottle filled with pale-gold perfume and capped cleanly with a brushed-brass cap); `@OUTFIT_REFERENCE` (Soft cream silk-blend collared blouse with subtle gold stud earrings)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the sunlit study. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` at chest-right, tapping the brass cap lightly once while delivering the disappearing-citrus hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the bottle steady and delivers the base-note anchor payoff.

## Main Production Prompt

### A. Video Objective
Build cultural storytelling prestige for `@PERSON_REFERENCE` in the niche fragrance community.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Cultured, expressive 30-year-old fragrance historian with sleek bob hairstyle and warm eyes) wearing `@OUTFIT_REFERENCE` (Soft cream silk-blend collared blouse with subtle gold stud earrings). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist apothecary study with soft-focus limestone wall behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.2 study bokeh.

### F. Lighting
Warm morning window sunlight from camera-left refracting cleanly through the fluted glass.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the sunlit study. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` at chest-right, tapping the brass cap lightly once while delivering the disappearing-citrus hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the bottle steady and delivers the base-note anchor payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "Ever wonder why your favorite fresh citrus cologne smells incredible for twenty minutes and then disappears? Citrus molecules are ultra-light—always look for cedar or musk underneath to anchor them." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, cap opening mid-sentence, spray mist spawning, garbled bottle labels, or lip-sync drift.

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

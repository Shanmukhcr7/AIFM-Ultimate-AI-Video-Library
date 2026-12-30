# AI-076: The Virtual Florist 45-Degree Stem-Trim Vase Secret

Category: AI Influencer Content
Subcategory: Home & Craft Personas
Concept ID: AI-076
Target Audience: Home decorators and fresh-flower buyers aged 22–55
Recommended Platform: Instagram Reels / Pinterest Watch / TikTok (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI floral-designer persona (`@PERSON_REFERENCE`) stands behind a sunlit studio table beside a stationary matte-cream ceramic vase holding fresh white ranunculus stems (`@PRODUCT_REFERENCE`), sharing why cutting flower stems straight across starves them of water compared to a clean 45-degree diagonal cut.

## Creative Objective

Establish warm, creative floral-studio authority for `@PERSON_REFERENCE` with calm stationary blooms.

## Why This Concept Works

'Make grocery-store flowers last two full weeks' is a huge Pinterest/Instagram save magnet. Keeping the arranged vase stationary on the table avoids sharp floral-shears or dripping-water glitches.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` rests one hand lightly beside the ceramic vase (`@PRODUCT_REFERENCE`) while saying: "If your fresh flowers droop and die after just three days, look at how you cut the bottom of the stems."

## Required References

- `@PERSON_REFERENCE`: Warm, artistic 28-year-old floral designer with soft wavy hair and serene smile.
- `@VOICE_REFERENCE`: Warm, gentle creative-educator voice sample.
- `@PRODUCT_REFERENCE`: Matte-cream ceramic cylinder vase holding fresh white and blush ranunculus blooms resting stationary on wooden table
- `@OUTFIT_REFERENCE`: Soft sage-green linen studio apron over a cream cotton shirt.
- `@LOCATION_REFERENCE`: Bright sunlit floral studio with warm oak worktable and soft-focus plaster wall behind (zero sharp shears).

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Warm, artistic 28-year-old floral designer with soft wavy hair and serene smile)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright sunlit floral studio with warm oak worktable and soft-focus plaster wall behind (zero sharp shears))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-cream ceramic cylinder vase holding fresh white and blush ranunculus blooms resting stationary on wooden table); `@OUTFIT_REFERENCE` (Soft sage-green linen studio apron over a cream cotton shirt)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot behind the studio table. `@PRODUCT_REFERENCE` rests stationary at lower-right; `@PERSON_REFERENCE` rests one hand calmly beside the vase and delivers the 3-day-droop hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tilts one bare hand at a 45-degree angle to illustrate the stem cut and delivers the two-week-bloom payoff.

## Main Production Prompt

### A. Video Objective
Establish warm, creative floral-studio authority for `@PERSON_REFERENCE` with calm stationary blooms.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Warm, artistic 28-year-old floral designer with soft wavy hair and serene smile) wearing `@OUTFIT_REFERENCE` (Soft sage-green linen studio apron over a cream cotton shirt). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright sunlit floral studio with warm oak worktable and soft-focus plaster wall behind (zero sharp shears). Fixed spatial positions throughout.

### E. Cinematography
Eye-level 35mm equivalent lens on a locked tripod angled slightly across the table.

### F. Lighting
Soft morning daylight from a studio window at camera-left illuminating the delicate petals.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot behind the studio table. `@PRODUCT_REFERENCE` rests stationary at lower-right; `@PERSON_REFERENCE` rests one hand calmly beside the vase and delivers the 3-day-droop hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tilts one bare hand at a 45-degree angle to illustrate the stem cut and delivers the two-week-bloom payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your fresh flowers droop and die after just three days, look at how you cut the bottom of the stems. Slice at a clean 45-degree angle under cool water—they drink twice as fast." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, sharp scissors or knives spawning, petals wilting or falling mid-clip, water splashing, or lip-sync drift.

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

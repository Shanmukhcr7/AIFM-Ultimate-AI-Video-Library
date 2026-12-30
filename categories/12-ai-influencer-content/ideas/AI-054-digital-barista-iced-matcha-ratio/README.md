# AI-054: The Digital Home-Barista Iced Matcha Ratio Breakdown

Category: AI Influencer Content
Subcategory: Culinary & Café Personas
Concept ID: AI-054
Target Audience: Home-café creators and iced matcha drinkers aged 18–35
Recommended Platform: TikTok / Instagram Reels / Pinterest Watch (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI home-barista persona (`@PERSON_REFERENCE`) stands behind a bright oak kitchen counter beside a stationary ribbed glass of vibrant green iced matcha latte (`@PRODUCT_REFERENCE`), sharing the exact 2g-to-60ml whisk ratio that stops home matcha from tasting grassy or chalky.

## Creative Objective

Grow `@PERSON_REFERENCE` as a go-to aesthetic home-café instructor with crisp beverage color and clean counter geometry.

## Why This Concept Works

Iced matcha ratio videos get massive saves. Keeping the finished glass stationary on a cork coaster avoids messy whisking splashes and straw-lip artifacts.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the oak counter lightly beside `@PRODUCT_REFERENCE` while saying: "If your homemade iced matcha always tastes chalky and bitter, you're drowning it in way too much milk."

## Required References

- `@PERSON_REFERENCE`: Warm, aesthetic 25-year-old home-café creator with neat wavy hair and bright, friendly eyes.
- `@VOICE_REFERENCE`: Upbeat, warm café-creator voice sample.
- `@PRODUCT_REFERENCE`: Tall ribbed clear glass of vibrant ceremonial iced matcha latte resting stationary on a cork coaster
- `@OUTFIT_REFERENCE`: Soft sage-green linen short-sleeve button-down over a crisp white tee.
- `@LOCATION_REFERENCE`: Bright, sunlit apartment kitchen island with warm oak counter and soft-focus pale ceramic tile behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Warm, aesthetic 25-year-old home-café creator with neat wavy hair and bright, friendly eyes)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, sunlit apartment kitchen island with warm oak counter and soft-focus pale ceramic tile behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tall ribbed clear glass of vibrant ceremonial iced matcha latte resting stationary on a cork coaster); `@OUTFIT_REFERENCE` (Soft sage-green linen short-sleeve button-down over a crisp white tee)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot behind the oak island. `@PRODUCT_REFERENCE` rests stationary at lower-right; `@PERSON_REFERENCE` taps the counter lightly and delivers the chalky-matcha hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gestures lightly toward the glass and delivers the 2-gram ratio payoff.

## Main Production Prompt

### A. Video Objective
Grow `@PERSON_REFERENCE` as a go-to aesthetic home-café instructor with crisp beverage color and clean counter geometry.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Warm, aesthetic 25-year-old home-café creator with neat wavy hair and bright, friendly eyes) wearing `@OUTFIT_REFERENCE` (Soft sage-green linen short-sleeve button-down over a crisp white tee). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright, sunlit apartment kitchen island with warm oak counter and soft-focus pale ceramic tile behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 35mm equivalent lens on a locked tripod angled slightly across the counter.

### F. Lighting
Bright morning window daylight from camera-left illuminating the vibrant green matcha swirl.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot behind the oak island. `@PRODUCT_REFERENCE` rests stationary at lower-right; `@PERSON_REFERENCE` taps the counter lightly and delivers the chalky-matcha hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gestures lightly toward the glass and delivers the 2-gram ratio payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your homemade iced matcha always tastes chalky and bitter, you're drowning it in way too much milk. Two grams of tea, sixty mils of warm water, then pour over ice." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, ice cubes jumping inside the stationary glass, lifting the glass to sip, green liquid spilling, or lip-sync drift.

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

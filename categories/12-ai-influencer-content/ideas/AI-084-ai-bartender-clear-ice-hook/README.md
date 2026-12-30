# AI-084: The AI Bartender Clear-Ice Slow-Melt Cocktail Hook

Category: AI Influencer Content
Subcategory: Culinary & Mixology Personas
Concept ID: AI-084
Target Audience: Home mixologists and weekend cocktail hosts aged 24–50
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI craft-bartender persona (`@PERSON_REFERENCE`) stands behind a moody walnut home bar beside a stationary crystal rocks glass holding one large crystal-clear ice cube (`@PRODUCT_REFERENCE`, no pouring), explaining why cloudy freezer-tray ice waters down an Old Fashioned in four minutes.

## Creative Objective

Establish sleek, knowledgeable mixology authority for `@PERSON_REFERENCE` with crisp glassware refraction.

## Why This Concept Works

'Why your homemade cocktails taste watered down' hooks home hosts immediately. Keeping the rocks glass stationary on a coaster avoids liquid-splash or ice-clinking jitter.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the walnut bar lightly beside `@PRODUCT_REFERENCE` while saying: "If your homemade Old Fashioned tastes watered down after four sips, blame those tiny cloudy freezer ice cubes."

## Required References

- `@PERSON_REFERENCE`: Sharp, welcoming 32-year-old craft bartender with rolled sleeves and confident smile.
- `@VOICE_REFERENCE`: Smooth, welcoming craft-bartender voice sample.
- `@PRODUCT_REFERENCE`: Heavy crystal rocks glass holding one large crystal-clear square ice cube resting stationary on a dark slate coaster
- `@OUTFIT_REFERENCE`: Crisp dark-charcoal button-down shirt with sleeves rolled to mid-forearm.
- `@LOCATION_REFERENCE`: Moody walnut home bar with soft-focus dark shelving and steady warm-amber bar accent glow behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Sharp, welcoming 32-year-old craft bartender with rolled sleeves and confident smile)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Moody walnut home bar with soft-focus dark shelving and steady warm-amber bar accent glow behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavy crystal rocks glass holding one large crystal-clear square ice cube resting stationary on a dark slate coaster); `@OUTFIT_REFERENCE` (Crisp dark-charcoal button-down shirt with sleeves rolled to mid-forearm)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot behind the walnut bar. `@PRODUCT_REFERENCE` sits stationary at lower-right; `@PERSON_REFERENCE` taps the wood bar lightly and delivers the cloudy-ice hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gestures lightly toward the glass and delivers the directional-freezing payoff.

## Main Production Prompt

### A. Video Objective
Establish sleek, knowledgeable mixology authority for `@PERSON_REFERENCE` with crisp glassware refraction.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Sharp, welcoming 32-year-old craft bartender with rolled sleeves and confident smile) wearing `@OUTFIT_REFERENCE` (Crisp dark-charcoal button-down shirt with sleeves rolled to mid-forearm). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Moody walnut home bar with soft-focus dark shelving and steady warm-amber bar accent glow behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent lens on a locked tripod angled slightly across the bar.

### F. Lighting
Balanced 5000K key light from camera-left with warm amber bar rim light catching the crystal glass.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot behind the walnut bar. `@PRODUCT_REFERENCE` sits stationary at lower-right; `@PERSON_REFERENCE` taps the wood bar lightly and delivers the cloudy-ice hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gestures lightly toward the glass and delivers the directional-freezing payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your homemade Old Fashioned tastes watered down after four sips, blame those tiny cloudy freezer ice cubes. One big clear cube melts three times slower—pure flavor." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, lifting glass to drink mid-sentence, liquid splashing, ice cube melting/morphing, or lip-sync drift.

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

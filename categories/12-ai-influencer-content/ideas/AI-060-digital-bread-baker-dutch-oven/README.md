# AI-060: The Digital Bread Baker Sourdough Dutch-Oven Secret

Category: AI Influencer Content
Subcategory: Culinary & Baking Personas
Concept ID: AI-060
Target Audience: Home sourdough bakers and weekend cooks aged 24–55
Recommended Platform: Instagram Reels / TikTok / Pinterest Watch (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI artisan-baker persona (`@PERSON_REFERENCE`) stands behind a warm wooden kitchen counter beside a stationary matte-cream enameled cast-iron Dutch oven (`@PRODUCT_REFERENCE`, lid closed, zero steam), sharing why baking sourdough on an open sheet pan gives flat loaves while trapping steam inside a preheated Dutch oven gives a bakery ear.

## Creative Objective

Build cozy, expert artisan-baking authority for `@PERSON_REFERENCE` with clean cast-iron cookware.

## Why This Concept Works

'Why my sourdough loaf comes out flat like a pancake' is the #1 beginner baker question. Keeping the Dutch oven closed and stationary on the counter avoids hot-oven and steam-cloud flicker.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the brass knob on top of `@PRODUCT_REFERENCE` lightly once while saying: "If your homemade sourdough always spreads out flat instead of rising tall, stop baking it on an open tray."

## Required References

- `@PERSON_REFERENCE`: Warm, cheerful 30-year-old artisan baker with soft flour-free linen apron and welcoming smile.
- `@VOICE_REFERENCE`: Warm, encouraging artisan-baker voice sample.
- `@PRODUCT_REFERENCE`: Matte-cream enameled cast-iron Dutch oven with brushed brass lid knob resting stationary on a wooden trivet
- `@OUTFIT_REFERENCE`: Natural oatmeal linen baker's apron over a soft charcoal long-sleeve Henley.
- `@LOCATION_REFERENCE`: Warm sunlit farmhouse kitchen with oak counter and soft-focus ceramic shelves behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Warm, cheerful 30-year-old artisan baker with soft flour-free linen apron and welcoming smile)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit farmhouse kitchen with oak counter and soft-focus ceramic shelves behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-cream enameled cast-iron Dutch oven with brushed brass lid knob resting stationary on a wooden trivet); `@OUTFIT_REFERENCE` (Natural oatmeal linen baker's apron over a soft charcoal long-sleeve Henley)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot behind the counter. `@PRODUCT_REFERENCE` rests stationary at lower-right; `@PERSON_REFERENCE` taps the brass knob lightly once and delivers the flat-loaf hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests one hand calmly beside the pot and delivers the trapped-steam oven-spring payoff.

## Main Production Prompt

### A. Video Objective
Build cozy, expert artisan-baking authority for `@PERSON_REFERENCE` with clean cast-iron cookware.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Warm, cheerful 30-year-old artisan baker with soft flour-free linen apron and welcoming smile) wearing `@OUTFIT_REFERENCE` (Natural oatmeal linen baker's apron over a soft charcoal long-sleeve Henley). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit farmhouse kitchen with oak counter and soft-focus ceramic shelves behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 35mm equivalent lens on a locked tripod angled across the counter.

### F. Lighting
Warm morning window daylight from camera-left highlighting the matte-cream enamel and brass knob.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot behind the counter. `@PRODUCT_REFERENCE` rests stationary at lower-right; `@PERSON_REFERENCE` taps the brass knob lightly once and delivers the flat-loaf hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests one hand calmly beside the pot and delivers the trapped-steam oven-spring payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your homemade sourdough always spreads out flat instead of rising tall, stop baking it on an open tray. Trap the steam inside a heavy Dutch oven for twenty minutes—bakery crust every time." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, Dutch oven lid lifting mid-sentence, steam clouds obscuring frame, flying flour dust, or lip-sync drift.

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

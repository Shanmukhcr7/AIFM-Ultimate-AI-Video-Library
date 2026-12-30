# AI-071: The Virtual Espresso-Technician Grinder-Dial Calibration

Category: AI Influencer Content
Subcategory: Culinary & Coffee Tech Personas
Concept ID: AI-071
Target Audience: Home espresso makers and prosumer coffee gear owners aged 24–52
Recommended Platform: YouTube Shorts / TikTok / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI espresso-technician persona (`@PERSON_REFERENCE`) stands beside a calm home coffee bar where a sleek matte-black single-dose burr grinder (`@PRODUCT_REFERENCE`, idle and unplugged/cord-hidden) rests stationary at lower-right, explaining why changing grind size one click at a time fixes bitter espresso way faster than buying a \$2,000 machine.

## Creative Objective

Establish sharp, technical coffee-gear authority for `@PERSON_REFERENCE` with clean industrial-design framing.

## Why This Concept Works

Home espresso beginners blame their machine when 90% of flavor comes from grind size. Keeping the matte-black grinder stationary on the counter avoids vibrating-hopper or bean-spilling artifacts.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the brushed-aluminum collar of `@PRODUCT_REFERENCE` lightly once while saying: "Before you spend two thousand dollars upgrading your espresso machine, fix your grinder dial first."

## Required References

- `@PERSON_REFERENCE`: Sharp, friendly 32-year-old coffee-equipment technician with neat beard and helpful gaze.
- `@VOICE_REFERENCE`: Knowledgeable, practical coffee-tech voice sample.
- `@PRODUCT_REFERENCE`: Sleek matte-black single-dose espresso burr grinder with brushed-aluminum adjustment collar resting stationary on the counter
- `@OUTFIT_REFERENCE`: Soft heather-charcoal work overshirt over a clean white crew-neck tee.
- `@LOCATION_REFERENCE`: Warm walnut-and-marble home coffee corner with soft-focus pale tile behind (zero loose beans or steam).

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Sharp, friendly 32-year-old coffee-equipment technician with neat beard and helpful gaze)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm walnut-and-marble home coffee corner with soft-focus pale tile behind (zero loose beans or steam))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-black single-dose espresso burr grinder with brushed-aluminum adjustment collar resting stationary on the counter); `@OUTFIT_REFERENCE` (Soft heather-charcoal work overshirt over a clean white crew-neck tee)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot at the coffee counter. `@PRODUCT_REFERENCE` sits stationary at lower-right; `@PERSON_REFERENCE` taps the adjustment collar once and delivers the machine-upgrade hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests one hand calmly beside the grinder and delivers the 25-to-30-second shot-time payoff.

## Main Production Prompt

### A. Video Objective
Establish sharp, technical coffee-gear authority for `@PERSON_REFERENCE` with clean industrial-design framing.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Sharp, friendly 32-year-old coffee-equipment technician with neat beard and helpful gaze) wearing `@OUTFIT_REFERENCE` (Soft heather-charcoal work overshirt over a clean white crew-neck tee). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Warm walnut-and-marble home coffee corner with soft-focus pale tile behind (zero loose beans or steam). Fixed spatial positions throughout.

### E. Cinematography
Eye-level 35mm equivalent lens on a locked tripod angled slightly across the counter.

### F. Lighting
Bright morning daylight from camera-left highlighting the matte-black grinder and brushed collar.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot at the coffee counter. `@PRODUCT_REFERENCE` sits stationary at lower-right; `@PERSON_REFERENCE` taps the adjustment collar once and delivers the machine-upgrade hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests one hand calmly beside the grinder and delivers the 25-to-30-second shot-time payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "Before you spend two thousand dollars upgrading your espresso machine, fix your grinder dial first. Aim for double the weight out in twenty-eight seconds—instant café sweetness." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, grinder vibrating or coffee beans flying out, power cords snaking across the counter, steam clouds, or lip-sync drift.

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

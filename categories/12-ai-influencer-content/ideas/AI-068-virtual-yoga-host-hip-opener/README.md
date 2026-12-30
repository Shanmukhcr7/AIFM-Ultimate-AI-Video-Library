# AI-068: The Virtual Yoga Mobility Host Desk-Hip-Opener Cue

Category: AI Influencer Content
Subcategory: Fitness & Mobility Personas
Concept ID: AI-068
Target Audience: Desk workers with tight lower backs and beginner yogis aged 22–50
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI yoga-and-mobility host (`@PERSON_REFERENCE`) stands upright in a sunlit hardwood studio (`@LOCATION_REFERENCE`), wearing fitted terracotta studio activewear (`@OUTFIT_REFERENCE`), explaining why stretching your hamstrings won't fix lower-back stiffness from sitting 8 hours—opening your tight hip flexors will.

## Creative Objective

Establish calming, anatomical mobility expertise for `@PERSON_REFERENCE` without awkward floor contortions.

## Why This Concept Works

'Why touching your toes never fixes lower-back tightness' immediately stops desk workers mid-scroll. Standing upright with clear hand placement on the front hip flexor keeps posture and lip-sync flawless.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` places one open hand lightly on their upper hip crease while saying: "If your lower back feels locked up after eight hours at a desk, stop stretching your hamstrings—open your hip flexors."

## Required References

- `@PERSON_REFERENCE`: Poised, grounded 29-year-old yoga mobility instructor with warm smile and calm eyes.
- `@VOICE_REFERENCE`: Grounded, soothing mobility-coach voice sample.
- `@OUTFIT_REFERENCE`: Fitted terracotta-clay studio long-sleeve top and high-waisted dark charcoal leggings.
- `@LOCATION_REFERENCE`: Bright, airy hardwood yoga studio with sunlit cream plaster wall and subtle indoor plant leaf at frame-left.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Poised, grounded 29-year-old yoga mobility instructor with warm smile and calm eyes)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, airy hardwood yoga studio with sunlit cream plaster wall and subtle indoor plant leaf at frame-left)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Fitted terracotta-clay studio long-sleeve top and high-waisted dark charcoal leggings)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the sunlit studio. `@PERSON_REFERENCE` places one hand lightly near their front hip/waist once and delivers the hamstring-myth hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` stands tall with open chest and delivers the 60-second lunge-stretch payoff.

## Main Production Prompt

### A. Video Objective
Establish calming, anatomical mobility expertise for `@PERSON_REFERENCE` without awkward floor contortions.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Poised, grounded 29-year-old yoga mobility instructor with warm smile and calm eyes) wearing `@OUTFIT_REFERENCE` (Fitted terracotta-clay studio long-sleeve top and high-waisted dark charcoal leggings). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright, airy hardwood yoga studio with sunlit cream plaster wall and subtle indoor plant leaf at frame-left. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 soft studio bokeh.

### F. Lighting
Warm morning window daylight from camera-left with clean hardwood bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the sunlit studio. `@PERSON_REFERENCE` places one hand lightly near their front hip/waist once and delivers the hamstring-myth hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` stands tall with open chest and delivers the 60-second lunge-stretch payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your lower back feels locked up after eight hours at a desk, stop stretching your hamstrings—open your hip flexors. Sixty seconds in a gentle kneeling lunge releases your whole spine." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, sudden floor-yoga poses distorting limbs, wall mirrors behind head, distorted fingers, or lip-sync drift.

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

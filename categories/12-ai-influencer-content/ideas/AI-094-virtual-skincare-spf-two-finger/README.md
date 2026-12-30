# AI-094: The Virtual Skincare Minimalist Two-Finger SPF Rule

Category: AI Influencer Content
Subcategory: Beauty & Skincare Personas
Concept ID: AI-094
Target Audience: Daily sunscreen wearers and skincare beginners aged 18–45
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI skincare creator (`@PERSON_REFERENCE`) stands in bright morning bathroom daylight holding a sleek matte-cream SPF 50 sunscreen tube (`@PRODUCT_REFERENCE`, cap closed) at chest-right, explaining why a pea-sized dot of sunscreen gives barely SPF 10 protection compared to the full two-finger length rule.

## Creative Objective

Deliver high-save sun-protection education through `@PERSON_REFERENCE`.

## Why This Concept Works

'Pea-sized sunscreen barely protects you' is one of the highest-sharing skincare education hooks. Keeping the tube capped avoids messy white cream streaks.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` holds up two clean bare fingers lightly beside `@PRODUCT_REFERENCE` while saying: "If you only dab a tiny pea-sized dot of sunscreen on your face every morning, you aren't getting SPF 50."

## Required References

- `@PERSON_REFERENCE`: Fresh, radiant 27-year-old skincare educator with natural glowing skin and neat ponytail.
- `@VOICE_REFERENCE`: Warm, clear skincare-educator voice sample.
- `@PRODUCT_REFERENCE`: Sleek matte-cream SPF 50 daily sunscreen tube with closed flip cap.
- `@OUTFIT_REFERENCE`: Soft sage-green ribbed cotton loungewear top.
- `@LOCATION_REFERENCE`: Bright, clutter-free tiled bathroom wall with soft morning daylight (no mirror behind head).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Fresh, radiant 27-year-old skincare educator with natural glowing skin and neat ponytail)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, clutter-free tiled bathroom wall with soft morning daylight (no mirror behind head))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-cream SPF 50 daily sunscreen tube with closed flip cap); `@OUTFIT_REFERENCE` (Soft sage-green ribbed cotton loungewear top)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the sunlit bathroom. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` at chest-right, raising two bare fingers lightly once while delivering the pea-sized-dot hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the closed tube steady and delivers the two-finger-length payoff.

## Main Production Prompt

### A. Video Objective
Deliver high-save sun-protection education through `@PERSON_REFERENCE`.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Fresh, radiant 27-year-old skincare educator with natural glowing skin and neat ponytail.

### D. Environment, Physical Geography & Prop Continuity
Bright, clutter-free tiled bathroom wall with soft morning daylight (no mirror behind head). Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod.

### F. Lighting
Soft morning daylight from a frosted window at camera-left with clean tile bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the sunlit bathroom. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` at chest-right, raising two bare fingers lightly once while delivering the pea-sized-dot hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the closed tube steady and delivers the two-finger-length payoff.

### H. Audio
"If you only dab a tiny pea-sized dot of sunscreen on your face every morning, you aren't getting SPF 50. Measure two full finger lengths for your face and neck."

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, white sunscreen cream squeezing out onto fingers, mirror reflections behind head, or lip-sync drift.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/`, anchoring Scene 2 to `@PREVIOUS_SCENE_LAST_FRAME`.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate `@LOCATION_REFERENCE` using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as `@PREVIOUS_SCENE_LAST_FRAME`, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** `[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 15 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-30; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

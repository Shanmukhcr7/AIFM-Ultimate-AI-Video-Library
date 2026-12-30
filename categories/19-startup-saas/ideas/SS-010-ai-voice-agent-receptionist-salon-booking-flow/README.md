# SS-010: AI Voice Agent Receptionist Effortless Booking

Category: Startup and SaaS Commercials
Subcategory: Voice AI & Conversational SaaS
Concept ID: SS-010
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video + Reference-to-Video
Target Audience: Clinics, salons, local service SMBs
Recommended Platform: Instagram Reels, TikTok, LinkedIn
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Show how AI voice agents capture every inbound booking while founders focus on real craft.

## Visual Hook

Clean voice waveform pulsing softly on a reception tablet while the owner stays 100% present with a client.

## Creative Objective

Sell AI phone receptionist SaaS to appointment-based SMBs.

## Why This Concept Works

Business owners hate missing calls mid-client; showing calm presence sells instantly.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A busy 31-year-old boutique salon owner focused happily on styling/client care without touching a ringing phone.
- `@PRODUCT_REFERENCE` (required): Sleek desk tablet displaying a subtle glowing waveform and clean emerald 'Booked: Thu 3:00 PM' card.
- `@LOCATION_REFERENCE` (required): Warm sunlit minimalist boutique studio with travertine counter and dried botanicals.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A busy 31-year-old boutique salon owner focused happily on styling/client care without touching a ringing phone.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit minimalist boutique studio with travertine counter and dried botanicals.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek desk tablet displaying a subtle glowing waveform and clean emerald 'Booked: Thu 3:00 PM' card.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–7s):
Duration: 7 seconds.
Reception desk tablet pulses with a calm smooth amber-emerald audio waveform as a slot locks onto calendar.

Scene 2 (7–15s):
Duration: 8 seconds.
Camera shifts softly to the salon owner smiling warmly with an in-person client, completely uninterrupted.

## Main Production Prompt

### A. Video Objective
Sell AI phone receptionist SaaS to appointment-based SMBs.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A busy 31-year-old boutique salon owner focused happily on styling/client care without touching a ringing phone.. Sleek desk tablet displaying a subtle glowing waveform and clean emerald 'Booked: Thu 3:00 PM' card..

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit minimalist boutique studio with travertine counter and dried botanicals.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 50mm dolly glide past the sunlit reception tablet toward the smiling owner in background.

### F. Lighting
Warm afternoon sunlight streaming through linen curtains across pale stone counter.

### G. Motion, Physics & Action Timing
Reception desk tablet pulses with a calm smooth amber-emerald audio waveform as a slot locks onto calendar. Camera shifts softly to the salon owner smiling warmly with an in-person client, completely uninterrupted.

### H. Audio
Warm soft acoustic room tone, subtle pleasant calendar chime, calm @VOICE_REFERENCE greeting fade.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
robotic sci-fi hologram head, garbled text, distorted faces, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 7s / 8s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

## How to Generate

1. Generate or stage `@LOCATION_REFERENCE` first using [location-sheet.md](prompts/location/location-sheet.md) with zero people or hero clutter.
2. Generate `@PRODUCT_REFERENCE` / talent sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
3. Run [scene-01.md](prompts/scenes/scene-01.md) using Image-to-Video / Reference-to-Video.
4. Export the crisp last frame of Scene 1 as `@PREVIOUS_SCENE_LAST_FRAME` and run [scene-02.md](prompts/scenes/scene-02.md).
5. Always obtain explicit written consent before using any real person's likeness or cloned voice (`@PERSON_REFERENCE` / `@VOICE_REFERENCE`).

## Prompt Engineering Breakdown

- **Reference Separation:** Locking `@LOCATION_REFERENCE` independently from `@PRODUCT_REFERENCE` prevents set geometry from warping when camera movement begins.
- **Last-Frame Chaining:** `@PREVIOUS_SCENE_LAST_FRAME` eliminates jarring exposure jumps between Scene 1 and Scene 2.
- **Raw Audio Discipline:** Explicit foley and ambient room tone prevent synthetic stock-music hallucinations.

## Common Mistakes

- Overcrowding the first prompt with multiple camera moves at once.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` when transitioning to Scene 2, causing lighting or prop drift.
- Leaving negative constraints generic instead of targeting category-specific failure modes.

## Improvement Tips

- If motion feels rushed, trim secondary background action and emphasize 24fps 180-degree shutter smoothness.
- If texture softens on the hero subject, tighten the lens focal length description and anchor with a cleaner keyframe still.

## Research References

- Inspired by Inspired by SMB Voice AI SaaS reels on TikTok & Instagram (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

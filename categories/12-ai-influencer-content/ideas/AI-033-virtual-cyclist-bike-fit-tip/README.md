# AI-033: The Virtual Cycling & Triathlete Bike-Fit Tip

Category: AI Influencer Content
Subcategory: Fitness & Endurance Personas
Concept ID: AI-033
Target Audience: Road cyclists, Peloton/indoor riders, and triathletes aged 22–52
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI cycling-coach persona (`@PERSON_REFERENCE`) stands in a bright garage/home-bike studio beside a stationary road bike mounted cleanly in the background (`@LOCATION_REFERENCE`, zero spinning wheels or spokes), wearing sleek matte-navy cycling jersey attire (`@OUTFIT_REFERENCE`) while sharing a high-value bike-fit tip ("if your knees ache at the front, your saddle is too low").

## Creative Objective

Establish a knowledgeable, relatable AI cycling-performance persona (`@PERSON_REFERENCE`) with clean bike-studio framing and zero spoke-flicker artifacts.

## Why This Concept Works

"Why your knees hurt after a 30-minute indoor or road ride" is a massive save-magnet for both outdoor cyclists and stationary-bike riders. Keeping the road bike stationary and softly blurred behind `@PERSON_REFERENCE` avoids spinning-wheel moiré while locking facial identity.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps their own knee lightly once or gestures lightly toward the stationary bike saddle behind while saying: *"If the front of your knees ache twenty minutes into every ride, raise your saddle half an inch today."*

## Required References

- `@PERSON_REFERENCE`: Fit, athletic character sheet of the AI cycling coach.
- `@VOICE_REFERENCE`: Clear, encouraging endurance-coach voice sample.
- `@OUTFIT_REFERENCE`: Fitted matte-navy cycling jersey (full-zip closed cleanly) with clean athletic collar.
- `@LOCATION_REFERENCE`: Bright, clean home cycling corner with a stationary matte-black road bike softly out of focus at frame-left background (zero spinning wheels).

## Expected Production Requirements

- 9:16 vertical frame (1080x1920)
- Stationary background bike at `f/2.2` soft bokeh (zero spinning spokes)
- Helmet off so face and hair stay 100% clear for lip-sync

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Fit, athletic character sheet of the AI cycling coach.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, clean home cycling corner with a stationary matte-black road bike softly out of focus at frame-left background (zero spinning wheels).)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Fitted matte-navy cycling jersey (full-zip closed cleanly) with clean athletic collar.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (`0–8s`)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (`8–15s`)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in `@LOCATION_REFERENCE`. `@PERSON_REFERENCE` gestures lightly toward the soft-focus road bike behind and delivers the front-knee-pain hook.
- **Scene 2 (8–15s):** `@PERSON_REFERENCE` faces forward cleanly with encouraging coach posture and delivers the 15-degree knee-bend payoff.

## Main Production Prompt

### A. Video Objective
Grow `@PERSON_REFERENCE` as a trusted AI cycling-and-triathlon coach sharing injury-prevention bike-fit tips.

### B. Visual Style
Crisp, energetic athletic-studio reel, 9:16 vertical framing, photorealistic matte technical cycling jersey, clean garage/studio wall tones, and soft road-bike bokeh.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` wearing `@OUTFIT_REFERENCE`, standing poised in a bright cycling studio. Encouraging, knowledgeable coach expression. Left hand gestures lightly once toward the stationary road bike behind at frame-left in the first 2.5 seconds, then lowers naturally out of frame.

### D. Environment, Physical Geography & Prop Continuity
Clean home cycling studio (`@LOCATION_REFERENCE`) with soft-focus cream plaster wall behind and a stationary road bike parked quietly out of focus at frame-left background. Zero spinning wheels, zero loose tools.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, shallow depth of field (f/2.2 equivalent) keeping `@PERSON_REFERENCE` sharp against clean bike bokeh.

### F. Lighting
Bright morning daylight from a side garage/studio window at camera-left (key light), clean bounce fill at camera-right, bright catchlights in the eyes.

### G. Motion, Physics & Action Timing
- 0.0–2.5s: `@PERSON_REFERENCE` gestures lightly once toward the stationary bike saddle behind while speaking the opening hook.
- 2.5–10.0s: Hand lowers out of frame; `@PERSON_REFERENCE` speaks clearly and enthusiastically to camera with natural head nods.
- 10.0–15.0s: Confident coach smile and steady eye contact on the closing fit rule.

### H. Audio
Encouraging, clear coach voice in `@VOICE_REFERENCE`: *"If the front of your knees ache twenty minutes into every ride, raise your saddle half an inch today. Aim for a slight bend at the bottom—instant relief."* Quiet studio tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` smiling confidently at center with the stationary road bike softly blurred at frame-left.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, background bike wheels spinning or spokes shimmering, jersey zipper opening mid-sentence, distorted fingers, or lip-sync drift.

## Happy Wan Prompt

[Subject & References]: `@PERSON_REFERENCE` wearing `@OUTFIT_REFERENCE`, standing in a bright clean cycling studio (`@LOCATION_REFERENCE`) with a stationary road bike softly out of focus behind at frame-left.
[Action & Timing]: Locked 9:16 50mm portrait shot. In the first 2.5 seconds, `@PERSON_REFERENCE` gestures lightly once toward the stationary bike behind, then lowers their hand and speaks encouragingly to camera.
[Environment & Lighting]: Clean matte wall and stationary bike bokeh behind (zero spinning wheels), bright morning window daylight from camera-left.
[Audio & Style]: Photorealistic cycling-coach reel, clear voice in `@VOICE_REFERENCE`, no music.
[Constraints]: Strict facial identity lock to `@PERSON_REFERENCE`, bike stationary and blurred, clean five-finger anatomy.

## Seedance Prompt

9:16 vertical AI cycling-coach reel of `@PERSON_REFERENCE` (`@OUTFIT_REFERENCE`) in a bright cycling studio (`@LOCATION_REFERENCE`).
Shot 1 (0–8s): Locked 50mm portrait framing, bright morning daylight from left. `@PERSON_REFERENCE` gestures lightly once toward the stationary bike behind and speaks in `@VOICE_REFERENCE`: "If the front of your knees ache twenty minutes into every ride, raise your saddle half an inch today."
Shot 2 (8–15s): Seamless continuation anchored to `@PREVIOUS_SCENE_LAST_FRAME`; `@PERSON_REFERENCE` faces forward encouragingly and finishes: "Aim for a slight bend at the bottom—instant relief." Locked identity, static background bike, accurate lip-sync.

## Kling Prompt

Photorealistic 9:16 cycling-coach video of `@PERSON_REFERENCE` wearing `@OUTFIT_REFERENCE` in a sunlit home cycling studio (`@LOCATION_REFERENCE`). Locked 50mm tripod framing with creamy bokeh over a stationary road bike behind at frame-left. `@PERSON_REFERENCE` gestures lightly toward the bike at the start, then speaks smoothly and encouragingly to camera with accurate lip-sync. Morning daylight from camera-left keeps skin tones and technical jersey crisp. Keep facial identity locked, bike static, and hand anatomy natural.

## How to Generate

1. Prepare `@PERSON_REFERENCE` character sheet, `@OUTFIT_REFERENCE` (helmet off for clear facial recognition), `@LOCATION_REFERENCE` (stationary bike in soft bokeh), and `@VOICE_REFERENCE`.
2. Keep bike wheels completely still and out of focus (`f/2.2`) so thin spokes never shimmer.
3. Splice 2-second real indoor-trainer pedal-stroke B-roll in editing.
4. Generate as a 15s clip or two 7.5s clips via `@PREVIOUS_SCENE_LAST_FRAME`.

## Prompt Engineering Breakdown

- **Formula:** `[CYCLIST COACH PERSONA] + [BIKE GESTURE] + [BOKEH STATIONARY BIKE] + [50MM F/2.2] + [LEFT WINDOW KEY] + [SADDLE-HEIGHT RULE] + [VOICE_REFERENCE] + [IDENTITY/STATIC-SPOKE LOCK]`
- **Why helmet off?** Helmets and sunglasses obscure facial identity; keeping them off preserves 100% persona continuity.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 15s
- **Camera Motion:** Locked tripod
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Wearing a cycling helmet and wraparound sunglasses while talking.
- Riding on an indoor trainer while trying to deliver steady lip-sync.
- Keeping thin wire bike spokes razor-sharp in the background.

## Improvement Tips

- Reuse this exact studio `@LOCATION_REFERENCE` for a "Pain-Free Cycling" series.
- Add a clean "30° KNEE BEND" diagram overlay in post-production.

## Research References

- Observed Format: Saddle-height & Peloton knee-pain fix reels on TikTok and YouTube Shorts (Researched 2026-12-30; original concept adapted for `@PERSON_REFERENCE`).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

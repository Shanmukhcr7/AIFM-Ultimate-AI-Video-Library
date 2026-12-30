# AI-004: The Virtual Travel Host Café Terrace City-Guide Reel

Category: AI Influencer Content
Subcategory: Travel & Lifestyle Personas
Concept ID: AI-004
Target Audience: Solo travelers, digital nomads, and city-break planners aged 21–45
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI travel influencer (`@PERSON_REFERENCE`) sits at a charming sunlit European-style café terrace table beside a stationary ceramic espresso cup (`@LOCATION_REFERENCE`), wearing effortless linen travel attire (`@OUTFIT_REFERENCE`), sharing a crisp "skip the tourist-trap main square—do this neighborhood walk instead" city-guide tip.

## Creative Objective

Establish an aspirational, location-flexible AI travel host persona (`@PERSON_REFERENCE`) using clean seated café framing that keeps background street architecture calm and distortion-free.

## Why This Concept Works

Travelers save "skip the tourist trap" reels at high rates. Seating `@PERSON_REFERENCE` at a sunlit café table with soft-focus stone architecture behind (and zero busy walking crowds behind the head) delivers European travel escapism while locking facial identity.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` leans slightly forward over the bistro table with a conspiratorial, friendly smile while saying: *"If you're visiting Lisbon this spring, skip the overpriced main-square cafés and walk two blocks uphill instead."*

## Required References

- `@PERSON_REFERENCE`: High-resolution multi-angle character sheet of the AI travel host persona.
- `@VOICE_REFERENCE`: Warm, cultured travel-storyteller voice sample.
- `@OUTFIT_REFERENCE`: Soft olive-linen short-sleeve button-down with subtle gold necklace.
- `@LOCATION_REFERENCE`: Sunlit cobblestone café terrace with a marble bistro table, stationary ceramic espresso cup at lower-right, and soft-focus pastel stucco buildings behind (no moving pedestrians).

## Expected Production Requirements

- 9:16 vertical frame (1080x1920)
- Stationary espresso cup on table (no sipping mid-dialogue)
- Calm street background without walking crowds

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — High-resolution multi-angle character sheet of the AI travel host persona.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit cobblestone café terrace with a marble bistro table, stationary ceramic espresso cup at lower-right, and soft-focus pastel stucco buildings behind (no moving pedestrians).)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Soft olive-linen short-sleeve button-down with subtle gold necklace.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (`0–8s`)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (`8–15s`)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up seated shot at the bistro table (`@LOCATION_REFERENCE`). `@PERSON_REFERENCE` leans slightly forward with a warm smile and delivers the tourist-trap hook.
- **Scene 2 (8–15s):** `@PERSON_REFERENCE` gestures lightly open-palm over the table while delivering the neighborhood-viewpoint payoff.

## Main Production Prompt

### A. Video Objective
Position `@PERSON_REFERENCE` as a trusted, tasteful AI travel curator sharing insider neighborhood recommendations.

### B. Visual Style
Warm, sun-drenched travel-editorial reel, 9:16 vertical framing, photorealistic linen fabric weave, marble bistro tabletop, and soft-focus pastel European street tones.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` wearing `@OUTFIT_REFERENCE`, seated comfortably at a café terrace table. Warm, engaging, insider facial expression. Hands rest naturally on the table edge, lifting once for a light open-palm conversational gesture before settling calmly.

### D. Environment, Physical Geography & Prop Continuity
Sunlit café terrace (`@LOCATION_REFERENCE`) with a stationary white ceramic espresso cup on a saucer at lower-right foreground. Soft-focus sunlit stucco facade and wrought-iron balcony behind; zero moving pedestrians or vehicles.

### E. Cinematography
Eye-level 35mm equivalent lens on a steady tripod across the bistro table, shallow depth of field (f/2.4 equivalent) keeping `@PERSON_REFERENCE` crisp against dreamy background bokeh.

### F. Lighting
Warm late-morning Mediterranean sunlight from camera-left (key light), soft architectural bounce fill from camera-right, natural eye catchlights and warm hair highlights.

### G. Motion, Physics & Action Timing
- 0.0–2.5s: `@PERSON_REFERENCE` leans forward 2 inches with an inviting smile while speaking the opening city-guide hook.
- 2.5–10.0s: `@PERSON_REFERENCE` speaks directly to camera with natural head nods and one brief open-palm gesture over the table.
- 10.0–15.0s: Warm, knowing smile and steady eye contact on the closing tip.

### H. Audio
Warm, cultured voice in `@VOICE_REFERENCE`: *"If you're visiting Lisbon this spring, skip the overpriced main-square cafés and walk two blocks uphill instead. Half the price, quiet tiled streets, and the best sunset view in town."* Quiet outdoor terrace ambience; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` smiling warmly at the bistro table with the stationary espresso cup crisp at lower-right.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, lifting the espresso cup to sip mid-sentence, pedestrians warping in the background street, necklace vanishing, distorted fingers, or lip-sync drift.

## Happy Wan Prompt

[Subject & References]: `@PERSON_REFERENCE` wearing `@OUTFIT_REFERENCE`, seated at a sunlit European café terrace bistro table (`@LOCATION_REFERENCE`) with a stationary ceramic espresso cup at lower-right.
[Action & Timing]: Steady 9:16 35mm tripod shot. `@PERSON_REFERENCE` leans slightly forward in the first 2.5 seconds with a warm insider smile, then speaks directly to camera with natural head nods and a brief relaxed hand gesture.
[Environment & Lighting]: Soft-focus sunlit pastel stucco buildings behind with zero moving crowds, warm morning sunlight from camera-left.
[Audio & Style]: Photorealistic travel-influencer reel, warm voice in `@VOICE_REFERENCE`, quiet ambience.
[Constraints]: Strict facial identity lock to `@PERSON_REFERENCE`, espresso cup stationary on table, static street background, clean five-finger anatomy.

## Seedance Prompt

9:16 vertical AI travel-influencer reel of `@PERSON_REFERENCE` (`@OUTFIT_REFERENCE`) at a sunlit café terrace (`@LOCATION_REFERENCE`).
Shot 1 (0–8s): Eye-level 35mm framing, warm morning sunlight from left. `@PERSON_REFERENCE` leans slightly forward and speaks in `@VOICE_REFERENCE`: "If you're visiting Lisbon this spring, skip the overpriced main-square cafés and walk two blocks uphill instead."
Shot 2 (8–15s): Seamless continuation anchored to `@PREVIOUS_SCENE_LAST_FRAME`; `@PERSON_REFERENCE` gestures lightly open-palm over the table and finishes: "Half the price, quiet tiled streets, and the best sunset view in town." Locked identity, static background, accurate lip-sync.

## Kling Prompt

Photorealistic 9:16 travel-influencer video of `@PERSON_REFERENCE` wearing `@OUTFIT_REFERENCE` seated at a sunlit European café bistro table (`@LOCATION_REFERENCE`). Steady eye-level 35mm tripod framing with creamy bokeh over pastel street architecture behind. A ceramic espresso cup sits stationary at lower-right. `@PERSON_REFERENCE` leans in warmly at the start and speaks smoothly to camera with natural expressions and accurate lip-sync. Keep facial identity locked, background street free of moving crowds, and hand anatomy natural.

## How to Generate

1. Prepare `@PERSON_REFERENCE` character sheet, `@OUTFIT_REFERENCE`, `@LOCATION_REFERENCE` (empty café terrace background), and `@VOICE_REFERENCE`.
2. Explicitly forbid moving pedestrians in the background street so temporal coherence stays 100% locked on `@PERSON_REFERENCE`'s face.
3. Keep the espresso cup stationary on the table rather than drinking mid-speech.
4. Generate as a 15s clip or two 7.5s clips via `@PREVIOUS_SCENE_LAST_FRAME`.

## Prompt Engineering Breakdown

- **Formula:** `[LOCKED TRAVEL PERSONA] + [SEATED BISTRO TABLE] + [STATIC STREET BOKEH] + [35MM F/2.4] + [MEDITERRANEAN SUN KEY] + [LEAN-IN + OPEN-PALM TIP] + [VOICE_REFERENCE] + [IDENTITY/NO-CROWD LOCK]`
- **Why café terrace?** Gives rich travel atmosphere while keeping the creator seated and stationary for flawless lip-sync.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 15s
- **Camera Motion:** Locked tripod
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Prompting busy walking tourists behind the creator's head.
- Lifting the espresso cup to sip while speaking.
- Changing city backgrounds mid-sentence without a cut.

## Improvement Tips

- Swap `@LOCATION_REFERENCE` across Tokyo, Paris, and Amalfi café plates to run a multi-city AI travel series with the exact same `@PERSON_REFERENCE`.
- Splice 2-second real scenic street B-roll clips in editing.

## Research References

- Observed Format: "Skip the tourist trap" travel-creator reels on Instagram and TikTok (Researched 2026-12-30; original concept adapted for `@PERSON_REFERENCE`).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

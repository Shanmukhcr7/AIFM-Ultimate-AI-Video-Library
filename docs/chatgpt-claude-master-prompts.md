# ChatGPT & Claude Master Command Prompts (Client Delivery Pack)

This guide contains **ready-to-copy English commands** designed for **ChatGPT** and **Claude** so anyone can generate production-ready **10-second and 20-second AI video prompts**—including product promotions, cloned-likeness (`@PERSON_REFERENCE`), cloned-voice (`@VOICE_REFERENCE`), and multi-location scenes (`@LOCATION_REFERENCE`).

> **Privacy & Consent Reminder:** Only use your own likeness and voice, or those for which you have explicit, documented permission.

---

## Command 1: Generate a 10-Second Product Promotion Video (Cloned Image + Cloned Voice)

Copy and paste this into ChatGPT or Claude, replacing the bracketed `[...]` fields:

```text
Act as a Senior AI Video Creative Director and Prompt Engineer.
Create a complete 10-second vertical 9:16 AI UGC product promotion video prompt using the Hook-Body-CTA structure:
- 0.00–2.00s (Hook): Start mid-action with a bold visual + spoken hook under 8 words (no "Hey guys" or brand logo intro).
- 2.00–7.00s (Body): Physical product demonstration in close-up + clear benefit.
- 7.00–10.00s (CTA): Natural closing line and clean frame space for CTA text.

PRODUCT: [Describe your product and key benefit]
LOCATION: [e.g., Bright modern kitchen counter / sunlit studio desk]
REFERENCES:
- @PERSON_REFERENCE (my 3-panel character sheet: controls face, hair, build only; do NOT inherit grey studio backdrop or panel borders)
- @PRODUCT_REFERENCE (my product photo: controls label and silhouette)
- @VOICE_REFERENCE (my authorized cloned voice)

Output:
1. Main Production Prompt with Physical Geography, Acting Task (Motive/Goal/Obstacle/Tactic + Gaze/Blink Safety), 65–85mm portrait lens, Lighting, Physics, Timestamped Action Timing with END STATE, and Raw Audio (exact spoken words + room tone, no music).
2. Three model-adapted variants: Happy Wan (I2V), Seedance (multi-shot + native audio), and Kling (Bind Face Subject + Omni Reference).
```

---

## Command 2: Generate a 20-Second Multi-Location Video Using Cloned Image & Cloned Voice

Copy and paste this into ChatGPT or Claude to place yourself across 3–4 locations with one continuous script:

```text
Act as a Senior AI Video Creative Director.
Create a 20-second vertical 9:16 multi-location personal branding video prompt where I appear across 4 different locations while speaking one continuous script in my cloned voice (@VOICE_REFERENCE).

MY TOPIC / MESSAGE: [e.g., 3 lessons I learned building an AI startup / promoting my new product]
MY 4 LOCATIONS:
- Location 1 (0–5s Hook): [e.g., Busy coffee shop patio]
- Location 2 (5–10s Point 1): [e.g., Walking down a sunlit city street]
- Location 3 (10–15s Point 2): [e.g., Minimalist glass office]
- Location 4 (15–20s CTA): [e.g., Rooftop terrace at golden hour]

REFERENCES & CONTINUITY:
- @PERSON_REFERENCE (my 3-panel character sheet; do NOT inherit grey studio background or poses)
- @OUTFIT_REFERENCE (same outfit across all 4 locations for seamless match-cut continuity)
- @VOICE_REFERENCE (my cloned voice, 8–12 words per 5s shot for clean lip sync)

Rules:
- Keep chest-up 65–75mm eye-level framing consistent across all 4 locations.
- Include match-cut movement cues (e.g., slight gesture or weight shift on the cut).
- Include Acting Task + Gaze/Blink Safety ("never a frozen, glassy stare").
- Provide timestamped shots (0–5s, 5–10s, 10–15s, 15–20s) with END STATE before each HARD CUT.
- Provide tailored prompts for Happy Wan, Seedance, and Kling.
```

---

## Command 3: Build Your 3-Panel 16:9 Character Sheet (`@PERSON_REFERENCE`)

Run this before generating videos so your face never drifts across angles:

```text
Write an image-generation prompt for a 16:9 three-panel character sheet of me based on my uploaded selfie/photo (<<<image_1>>>):
- Left half: TWO full-body figures side by side (Front view and 180-degree Back view) on a seamless mid-grey studio backdrop with zero borders, frames, or studio equipment.
- CRITICAL: Erase the face on the front full-body figure into a smooth, blank, softly blurred skin-tone oval so the portrait panel is the ONLY face reference in the sheet.
- Right half: ONE large eye-level head-and-shoulders portrait showing my exact facial proportions, hair, jawline, and eyewear (if any).
- Outfit: [Describe exact outfit, fabric texture, and footwear].
- Lighting & Camera: Soft even tent-style neutral lighting, 50mm lens at ~3m for full body, short telephoto for portrait, plus 4 HEX color grade values.
```

---

## Command 4: Build a Location Anchor Sheet (`@LOCATION_REFERENCE`)

```text
Write a 16:9 wide cinematic location prompt for [Describe location, e.g., modern Mumbai cafe interior at late afternoon]:
- Describe foreground, midground, and background left-to-right.
- Use a 28mm/35mm rectilinear spherical lens with straight vertical lines and deep focus.
- Specify key light direction, color temperature (e.g., 3200K warm sun vs. 2700K practicals), and 6 exact HEX color values.
- Add negative locks: No haze, no fog, no readable text/logos/signs, no unintended crowds.
```

---

## Command 5: Generate 10 Original Concepts for Any Category in the AIFM Library

```text
You are using the AIFM – Ultimate AI Video Library standard.
Generate 10 genuinely distinct AI video concepts for Category [Number & Name, e.g., 01. AI Product Commercials].
Rules:
- Vary durations realistically across 8s, 10s, 15s, 20s, and 30s (never force all into 10s).
- Every concept must have a unique 0–3s visual hook (no repetitive variations).
- For each concept, include: Concept ID, Duration, Format, Visual Hook, Required References (@PERSON_REFERENCE / @PRODUCT_REFERENCE / @LOCATION_REFERENCE), Scene Breakdown with END STATE, Main 10-part Production Prompt (A–J), and separate adapted prompts for Happy Wan, Seedance, and Kling.
```

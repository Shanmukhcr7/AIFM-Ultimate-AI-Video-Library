---
name: voice-cloning-video-workflow
description: Design consent-first cloned-voice (@VOICE_REFERENCE) dialogue, pacing, acoustic room-tone matching, and lip-sync workflows for AI videos.
---

# Voice Cloning Video Workflow Skill

## Purpose
Synchronize authorized cloned voices (`@VOICE_REFERENCE`) with AI video performances cleanly across native audio-visual models and external lip-sync pipelines.

## When to Use
- Any talking-presenter, AI UGC, founder branding, or multi-location spoken concept.

## Required Inputs
- Script lines, target duration (`10s`, `20s`, `30s`), `@PERSON_REFERENCE`, and `@VOICE_REFERENCE`.

## Step-by-Step Instructions
1. Enforce consent: only use the user's own voice or explicitly authorized voices.
2. Keep spoken lines to **8–12 words per 5-second shot** for natural lip synchronization.
3. Frame talking shots at `65mm–85mm` eye-level MCU/MS (avoid extreme side profiles).
4. Specify exact dialogue timestamps (`1.00–2.40s: "..."`), delivery tone, room tone, and negative audio locks (*"No music. No narrator. No subtitles."*).

## Output Format
Timestamped dialogue block + raw production sound design + model-specific audio routing notes.

## Quality Standards
- Accurate single-utterance timing; zero overlapping speech unless scripted.

## Examples
- See `PB-001`, `UG-001`, and `ML-001`.

## Common Mistakes
- Cramming 35 words into a 5-second shot, causing rushed, unnatural mouth motion.

## References
- [docs/voice-cloning-guide.md](../../docs/voice-cloning-guide.md)
- [SECURITY.md](../../SECURITY.md)

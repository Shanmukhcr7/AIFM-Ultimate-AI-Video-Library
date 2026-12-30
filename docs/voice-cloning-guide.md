# Voice Cloning & Dialogue Video Guide

Synchronizing cloned or synthetic voices (`@VOICE_REFERENCE`) with AI video requires aligning audio pacing, facial framing, and emotional delivery.

> **Consent & Legal Notice:** Only clone your own voice or voices with explicit written authorization.

## Workflow Options

1. **Native Audio-Visual Models (e.g., Seedance 2.5+):**
   - Reference `@VOICE_REFERENCE` alongside `@PERSON_REFERENCE` and write concise, natural dialogue lines with explicit pacing cues (e.g., *"speaks calmly at a measured conversational pace"*).
2. **Silent Video + Dedicated Lip-Sync / Voice Pipeline (Happy Wan / Kling + Voice Tool):**
   - Generate the visual performance first with neutral, natural mouth movement or subtle expression.
   - Generate the speech track from `@VOICE_REFERENCE` at 24kHz/48kHz WAV.
   - Apply a dedicated lip-sync pass or audio-driven facial animation pass.

## Best Practices for Natural Lip Sync

- **Keep Sentences Short:** 8–12 words per 5-second shot prevents rushed articulation.
- **Avoid Extreme Profile Angles:** 3/4 or front-facing medium close-ups produce the cleanest mouth geometry.
- **Match Acoustic Space:** Add subtle room tone or outdoor ambience so the voice sits naturally inside `@LOCATION_REFERENCE`.

# AI Video Troubleshooting Guide

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| **Face/identity morphs mid-clip** | Subject too small in frame, fast head turn, or occlusion | Use MCU/MS framing, enable face-binding/reference lock, avoid hands crossing face |
| **Product logo or text warps** | Generated via T2V instead of I2V | Generate a crisp product keyframe first and animate with I2V; keep camera arc gentle |
| **Jittery or flickering background** | Conflicting lighting cues or over-complex motion | Simplify camera to one clear trajectory; specify steady key/fill lighting |
| **Unnatural limb/hand anatomy** | Complex multi-hand interaction described vaguely | Specify exact hand posture (e.g., *"right hand holds bottle neck steadily"*), avoid rapid finger motion |
| **Camera ignores movement instruction** | Contradictory framing + movement words | Pair compatible movements (e.g., *"slow dolly-in from medium shot to close-up"*), remove conflicting static cues |
| **Water/liquid looks viscous or frozen** | Missing frame-rate/physics cue | Specify physical speed (e.g., *"120fps slow-motion splash with fine translucent droplets"*) |

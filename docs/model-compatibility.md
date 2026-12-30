# Model Compatibility Guide

This library targets three primary AI video models: **Happy Wan**, **Seedance**, and **Kling**. Capabilities evolve across versions; never assume a parameter or feature works identically across all three.

## Compatibility Status Labels

- **Tested:** Verified through actual generation runs with documented settings and results.
- **Optimised but untested:** Prompt is tailored to the model's documented architecture and workflow, awaiting community/maintainer generation verification.
- **Partially supported:** Core workflow works, but specific features (e.g., native audio or multi-shot) require workarounds.
- **Unsupported:** Feature is not available in the model; an alternative workflow is provided.
- **Version dependent:** Behavior differs significantly between model versions (e.g., Wan 2.1 vs. Wan 2.2; Seedance 1.0 vs. 2.5+).

## Primary Model Profiles

### 1. Happy Wan (Wan 2.1 / Wan 2.2 Workflows)
- **Strengths:** Open-weights ecosystem (ComfyUI & hosted Happy Wan pipelines), strong I2V fidelity via Wan-VAE, Wan 2.2 MoE separation of macro-motion (high-noise) and micro-detail (low-noise), and reliable on-screen text rendering in English/Chinese.
- **Prompting Focus:** Clear starting-frame anchoring, explicit spatial/physics descriptions, camera trajectory clarity, and negative prompts (supported in ComfyUI/CFG pipelines).
- **Audio:** Typically silent in base I2V/T2V; pair with external foley/voiceover or Wan-Animate/audio pipelines.

### 2. Seedance (ByteDance Seedance 1.0 / 2.0 / 2.5+)
- **Strengths:** Native multi-shot cinematic sequences with cross-cut character/environment consistency (2.0+), simultaneous audio-visual generation and beat/action sync (2.5+), and `@` multimodal reference tagging (text, image, video, audio).
- **Prompting Focus:** Shot-by-shot narrative progression (`[Shot 1]` / `[Shot 2]`), explicit `@` reference bindings, and synchronized dialogue/foley cues.

### 3. Kling (Kling AI / Kling 1.6 / 2.x)
- **Strengths:** Motion Control (transferring choreography/performance from a reference video onto a static character image), Omni Reference / multi-asset character & product locking, `Bind Face Subject`, and Start/End Frame keyframe interpolation.
- **Prompting Focus:** Subject-action-camera separation, clean product/character reference sheets, start/end frame transitions, and realistic human body mechanics.

See [data/model-compatibility.json](../data/model-compatibility.json) for the machine-readable matrix.

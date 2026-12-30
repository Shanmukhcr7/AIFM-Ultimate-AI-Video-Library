---
name: ai-product-commercial-creator
description: Architect high-converting AI product commercials (8s-30s) with tactile macro physics, label protection, and Hook-Body-CTA or hero reveal structures.
---

# AI Product Commercial Creator Skill

## Purpose
Turn any physical or D2C product into a studio-grade commercial prompt without label warping or generic pedestal spins.

## When to Use
- Category `01` (Product Commercials), `02` (Electronics), `06` (Beauty), `07` (Food & Beverage), `16` (Jewellery), `17` (E-commerce).

## Required Inputs
- `@PRODUCT_REFERENCE`, target platform, duration (`8s`–`30s`), and core product benefit.

## Step-by-Step Instructions
1. Lock `@PRODUCT_REFERENCE` via Image-to-Video or Omni Reference (never pure T2V for branded labels).
2. Design a tactile 0–2s visual hook (liquid splash, macro texture, scale contrast, or problem-solution wipe).
3. Specify directional backlighting + negative fill so glass, metal, and packaging sculpt cleanly.
4. Keep camera arcs <= 35° to protect front label typography.

## Output Format
Complete concept file following `templates/video-concept-template.md`.

## Quality Standards
- Rigid product geometry; zero melting logos or detached caps.

## Examples
- See `PC-001` through `PC-006`.

## Common Mistakes
- Orbiting 180° around a bottle, forcing the model to hallucinate the unseen back.

## References
- [categories/01-product-commercials/README.md](../../categories/01-product-commercials/README.md)

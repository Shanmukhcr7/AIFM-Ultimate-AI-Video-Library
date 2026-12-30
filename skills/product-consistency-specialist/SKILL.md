---
name: product-consistency-specialist
description: Preserve exact product silhouette, label typography, caps, and packaging physics across AI video commercials.
---

# Product Consistency Specialist Skill

## Purpose
Prevent label gibberish, warped bottles, melting logos, and disappearing parts in AI product videos.

## When to Use
- Any commercial featuring a real physical product (`@PRODUCT_REFERENCE`).

## Required Inputs
- `@PRODUCT_REFERENCE`, product material (glass, matte plastic, metal, fabric), and hero action.

## Step-by-Step Instructions
1. Always pair `@PRODUCT_REFERENCE` with an I2V starting keyframe or Omni Reference (never pure T2V).
2. Keep camera orbit arcs under 35° so the unseen back of the product does not trigger label hallucination.
3. Specify exact hand grip or stationary placement (*"right thumb and index finger hold bottle neck steadily; label faces camera"*).
4. Add negative locks: *"Zero warped typography, zero melting logos, zero detached caps."*

## Output Format
`Prop Continuity` + `Lighting` + `Negative Instructions & Continuity Lock`.

## Quality Standards
- 100% rigid product geometry and legible label orientation.

## Examples
- See `PC-001` and `UG-001`.

## Common Mistakes
- Asking a character to spin a branded bottle rapidly in their hand.

## References
- [categories/01-product-commercials/ideas/PC-001-obsidian-serum-miniature-monolith.md](../../categories/01-product-commercials/ideas/PC-001-obsidian-serum-miniature-monolith.md)

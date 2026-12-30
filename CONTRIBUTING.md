# Contributing to AIFM – Ultimate AI Video Library

Thank you for helping build the **AIFM – Ultimate AI Video Library**! This repository is a structured, educational creative intelligence system for AI filmmakers, students, creators, and teams worldwide.

## Ways to Contribute

1. **New Video Concepts & Prompts:** Add original concepts to any of the 50 categories in `categories/`.
2. **Model Testing Reports:** Test existing `Optimised but untested` prompts in **Happy Wan**, **Seedance**, or **Kling**, and submit verified results.
3. **Prompt Improvements:** Refine camera, lighting, motion, or negative instructions to reduce artifacts and improve consistency.
4. **Research & Inspiration:** Document real-world creative formats in `research/` and category `references.md` files.
5. **AI Skills & Documentation:** Improve `skills/*/SKILL.md` or guides in `docs/`.

## Core Quality Rules

- **Originality First:** Never copy another creator's script, dialogue, or copyrighted commercial. Use external examples strictly as structural inspiration and record the source URL and research date.
- **No Fabricated Claims:** Never invent viral view counts, engagement stats, or model test results. Only mark a prompt as `Tested` if you have actually generated and verified it.
- **Follow the Universal Format:** Every concept must follow `templates/video-concept-template.md` and include all required sections (Objective, Visual Style, Subject, Environment, Cinematography, Lighting, Motion, Audio, Ending, Negative Instructions, Model Variants, and Educational Breakdowns).
- **Use Placeholders for Identity/Voice:** Never commit personal photos or voice files. Always use `@PERSON_REFERENCE`, `@VOICE_REFERENCE`, `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, `@OUTFIT_REFERENCE`, or `@PREVIOUS_SCENE_LAST_FRAME`.

## Contribution Workflow

1. **Fork & Branch:** Create a descriptive branch (e.g., `feat/pc-002-010-product-commercials` or `test/kling-fb-001`).
2. **Create or Edit Files:**
   - Place concepts in `categories/<NN-category-slug>/ideas/<CONCEPT-ID>-<slug>.md` (or follow the category layout).
   - Update `categories/<NN-category-slug>/references.md` if adding new research sources.
3. **Run Local Validation:**
   ```bash
   python scripts/validate_library.py
   python scripts/validate_metadata.py
   python scripts/check_duplicate_ideas.py
   python scripts/generate_index.py
   ```
4. **Open a Pull Request:** Fill out `.github/PULL_REQUEST_TEMPLATE.md` and attach any test notes or screenshots (without personal likenesses unless consented).

For detailed walkthroughs, see [docs/contribution-guide.md](docs/contribution-guide.md).

# Contribution Guide

## Step-by-Step: Adding a New Concept

1. Choose an open slot in `categories/<NN-category-slug>/ideas/`.
2. Copy `templates/video-concept-template.md`.
3. Assign the next sequential Concept ID (e.g., `PC-002`).
4. Fill out every section completely—do not leave placeholders like `TODO` in finished concepts.
5. Adapt the prompt genuinely for **Happy Wan**, **Seedance**, and **Kling**.
6. Set `Quality Status` honestly (`Prompt status: Draft` or `Completed`, `Model testing status: Optimised but untested` unless you actually ran a test).
7. Run the validation suite:
   ```bash
   python scripts/validate_library.py
   python scripts/validate_metadata.py
   python scripts/check_duplicate_ideas.py
   python scripts/generate_index.py
   ```

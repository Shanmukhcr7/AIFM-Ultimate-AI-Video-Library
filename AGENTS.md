# AGENTS.md — Universal AI Assistant & Coding Agent Instructions

This file provides standardized instructions for AI assistants and coding agents (Antigravity, Cursor, GitHub Copilot, OpenAI Codex, Gemini CLI, Claude Code, and general LLM chats) working with the **AIFM – Ultimate AI Video Library**.

## Repository Mission

This is an open-source creative intelligence system and knowledge library for AI video creation across **50 categories** (target: 5,000+ original concepts) and three primary video models: **Happy Wan**, **Seedance**, and **Kling**.

## Key Directories

- `categories/01-...` to `categories/50-...`: The 50 main video categories. Each contains `README.md`, `ideas/`, `prompts/`, `examples/`, and `references.md`.
- `skills/`: Reusable Agent Skills (`SKILL.md` with YAML frontmatter) for prompt engineering, model optimization, camera direction, character/product consistency, troubleshooting, and auditing.
- `templates/`: Canonical Markdown templates for concepts, prompts, research, model testing, and skills.
- `docs/`: Comprehensive educational guides (prompt engineering, model compatibility, personal identity, voice cloning, troubleshooting).
- `data/`: Machine-readable taxonomy (`categories.json`), `model-compatibility.json`, `library-index.json`, and `progress.json`.
- `scripts/`: Python validation and indexing scripts (`validate_library.py`, `validate_metadata.py`, `check_duplicate_ideas.py`, `generate_index.py`).

## Mandatory Rules for AI Agents

1. **Follow Templates Strictly:** When creating a new concept, use `templates/video-concept-template.md`. Never omit educational sections (`## How to Generate`, `## Prompt Engineering Breakdown`, `## Common Mistakes`, `## Improvement Tips`).
2. **Model Honesty:** Never invent unsupported parameters for Happy Wan, Seedance, or Kling. Consult `data/model-compatibility.json` and `docs/model-compatibility.md`. Never mark a prompt `Tested` unless the user provides actual generation test results.
3. **No Plagiarism or Fake Stats:** Never copy copyrighted scripts or invent view counts/engagement metrics.
4. **Personal Identity & Voice Safety:** Always use `@PERSON_REFERENCE`, `@VOICE_REFERENCE`, `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, `@OUTFIT_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` placeholders for personalized workflows, and include consent reminders.
5. **Validate After Edits:** Always run:
   ```bash
   python scripts/validate_library.py
   python scripts/validate_metadata.py
   python scripts/check_duplicate_ideas.py
   python scripts/generate_index.py
   ```

## Using Skills Across Tools

- **Antigravity / Claude Code / Agent Skills-compatible tools:** Load the relevant `skills/<skill-name>/SKILL.md` directly.
- **Cursor:** Reference `@skills/<skill-name>/SKILL.md` or `@AGENTS.md` in chat/composer.
- **GitHub Copilot:** Reference `#file:AGENTS.md` and `#file:skills/<skill-name>/SKILL.md`.
- **OpenAI Codex / Gemini CLI:** Read `AGENTS.md` at session start and load `skills/<skill-name>/SKILL.md` on demand.
- **ChatGPT / Claude Web:** Paste the contents of the relevant `skills/<skill-name>/SKILL.md` (excluding or keeping the YAML header) along with `templates/video-concept-template.md`.

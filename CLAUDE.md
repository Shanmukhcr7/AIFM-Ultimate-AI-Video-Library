# CLAUDE.md — Claude Code Instructions

Welcome, Claude! Follow the universal repository rules in [AGENTS.md](AGENTS.md) when working in **AIFM – Ultimate AI Video Library**.

## Quick Reference for Claude Code

1. **Before generating concepts or prompts**, read:
   - `templates/video-concept-template.md`
   - `data/model-compatibility.json`
   - The target category's `README.md` and `references.md`
2. **When optimizing prompts**, load the appropriate skill from `skills/`:
   - `skills/professional-video-prompt-engineer/SKILL.md`
   - `skills/happy-wan-prompt-optimizer/SKILL.md`
   - `skills/seedance-prompt-optimizer/SKILL.md`
   - `skills/kling-prompt-optimizer/SKILL.md`
   - `skills/prompt-quality-auditor/SKILL.md`
3. **Batch Generation Discipline:** Work in batches of 10–20 concepts per category, then run validation scripts before proceeding:
   ```bash
   python scripts/validate_library.py && python scripts/validate_metadata.py && python scripts/check_duplicate_ideas.py && python scripts/generate_index.py
   ```
4. **Status Integrity:** Keep `Quality Status` fields (`Research status`, `Prompt status`, `Model testing status`) accurate. Never claim `Tested` without real generation evidence.

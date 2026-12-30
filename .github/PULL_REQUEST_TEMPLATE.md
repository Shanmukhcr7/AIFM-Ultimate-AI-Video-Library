# Pull Request Template

## Summary of Changes

Describe what you added or updated (e.g., new concepts, model test results, skill updates, bug fixes).

## Type of Contribution

- [ ] New video concept(s) & prompts
- [ ] Model testing report (Happy Wan / Seedance / Kling)
- [ ] Prompt engineering improvement
- [ ] Research & reference documentation
- [ ] AI Skill (`skills/*/SKILL.md`) or documentation (`docs/`)
- [ ] Validation script / tooling improvement

## Checklist

- [ ] Followed `templates/video-concept-template.md` (all required sections included)
- [ ] Concepts are original (not copied from existing creators)
- [ ] Research URLs and dates are accurate (no fabricated metrics)
- [ ] Model compatibility labels and `Quality Status` are accurate (no fake `Tested` claims)
- [ ] No personal likenesses, voices, or secrets committed
- [ ] Ran `python scripts/validate_library.py`
- [ ] Ran `python scripts/validate_metadata.py`
- [ ] Ran `python scripts/check_duplicate_ideas.py`
- [ ] Ran `python scripts/generate_index.py`

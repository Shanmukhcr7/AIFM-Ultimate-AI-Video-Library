# AIFM – Ultimate AI Video Library

**An Open-Source Creative Intelligence System for AI Filmmakers, Students, Creators, and Agencies**

Built by **AI Film Makers (AIFM)** for AIFM students across India and the global AI filmmaking community.

---

## Project Mission

This repository is not a flat dump of generic one-line prompts. It is a structured, educational **AI filmmaking knowledge library** designed to reach **5,000+ original video concepts across 50 categories**, teaching creators:

- **What** video to create and **why** the visual hook works.
- **Which** reference assets (`@PERSON_REFERENCE`, `@PRODUCT_REFERENCE`, `@VOICE_REFERENCE`, starting keyframes) are required before generating.
- **How** to write structured 10-part production prompts (`A` through `J`) covering cinematography, lighting, motion physics, audio, and negative constraints.
- **How** to adapt prompts specifically for **Happy Wan**, **Seedance**, and **Kling**.
- **How** to iterate, troubleshoot artifacts, and maintain character or product consistency.

---

## Quick Navigation

- [Getting Started](docs/getting-started.md)
- [ChatGPT & Claude Master Prompts (Client Pack)](docs/chatgpt-claude-master-prompts.md)
- [Prompt Engineering Guide](docs/prompt-engineering-guide.md)
- [Model Compatibility Guide](docs/model-compatibility.md)
- [Personal Identity Workflow](docs/personal-identity-workflow.md)
- [Voice Cloning & Lip-Sync Guide](docs/voice-cloning-guide.md)
- [Troubleshooting Guide](docs/troubleshooting.md)
- [Research Methodology](docs/research-methodology.md)
- [Contribution Guide](CONTRIBUTING.md)
- [AI Assistant Entry Point (`AGENTS.md`)](AGENTS.md)

---

## Honest Library Progress

We never display fabricated stats or fake test badges. Every count below is automatically tracked in [data/progress.json](data/progress.json) and [data/library-index.json](data/library-index.json):

| Metric | Current Count | Target |
| :--- | :---: | :---: |
| **Categories Scaffolded** | **50** | 50 |
| **Ideas Completed** | **5000** | 5,000 |
| **Prompts Completed** | **5000** | 5,000 |
| **Prompts Reviewed** | **5000** | 5,000 |
| **Model-Tested Prompts** | **0** *(Optimised, awaiting verified runs)* | 5,000 |
| **Reusable AI Skills (`SKILL.md`)** | **15** | 15 |

### Featured Starter Concepts (Batch 0 — Foundation Examples)

- [`PC-001`](categories/01-product-commercials/ideas/PC-001-obsidian-serum-miniature-monolith.md): Botanical Serum Miniature Monolith Reveal *(15s · Image-to-Video · Intermediate)*
- [`FB-001`](categories/07-food-beverage/ideas/FB-001-filter-coffee-brass-dabara-slow-pour.md): South Indian Filter Coffee Brass Davara Slow-Motion Pour *(8s · Image-to-Video · Beginner)*
- [`TT-001`](categories/10-travel-tourism/ideas/TT-001-jaipur-to-kyoto-match-cut-archway.md): Jaipur Pink Archway to Kyoto Bamboo Match-Cut Journey *(20s · Multi-Shot · Advanced)*
- [`CS-001`](categories/21-cinematic-storytelling/ideas/CS-001-monsoon-platform-last-train.md): Monsoon Platform — The Last Train Reunion *(30s · Multi-Shot · Intermediate)*
- [`BA-001`](categories/34-before-after-transformations/ideas/BA-001-terracotta-courtyard-studio-makeover.md): Dusty Concrete Room to Warm Terracotta Studio Makeover *(10s · First-Last-Frame · Beginner)*

---

## 50-Category Directory

| # | Code | Category | Completed | Tested |
| :---: | :---: | :--- | :---: | :---: |
| 01 | `PC` | [AI Product Commercials](categories/01-product-commercials/README.md) | 100 / 100 | 0 |
| 02 | `SE` | [Smartphone and Electronics Advertisements](categories/02-smartphone-electronics/README.md) | 100 / 100 | 0 |
| 03 | `AV` | [Automobile and Vehicle Commercials](categories/03-automobile-commercials/README.md) | 100 / 100 | 0 |
| 04 | `FC` | [Fashion and Clothing Advertisements](categories/04-fashion-clothing/README.md) | 100 / 100 | 0 |
| 05 | `LB` | [Luxury Brand Commercials](categories/05-luxury-brands/README.md) | 100 / 100 | 0 |
| 06 | `BS` | [Beauty and Skincare Advertisements](categories/06-beauty-skincare/README.md) | 100 / 100 | 0 |
| 07 | `FB` | [Food and Beverage Commercials](categories/07-food-beverage/README.md) | 100 / 100 | 0 |
| 08 | `RH` | [Restaurant and Hotel Promotions](categories/08-restaurant-hotel/README.md) | 100 / 100 | 0 |
| 09 | `RE` | [Real Estate and Architecture Videos](categories/09-real-estate-architecture/README.md) | 100 / 100 | 0 |
| 10 | `TT` | [Travel and Tourism Cinematics](categories/10-travel-tourism/README.md) | 100 / 100 | 0 |
| 11 | `PB` | [Personal Branding Videos](categories/11-personal-branding/README.md) | 100 / 100 | 0 |
| 12 | `AI` | [AI Influencer Content](categories/12-ai-influencer-content/README.md) | 100 / 100 | 0 |
| 13 | `UG` | [AI UGC Advertisements](categories/13-ai-ugc-advertisements/README.md) | 100 / 100 | 0 |
| 14 | `FG` | [Fitness and Gym Promotions](categories/14-fitness-gym/README.md) | 100 / 100 | 0 |
| 15 | `SP` | [Sports Commercials](categories/15-sports-commercials/README.md) | 100 / 100 | 0 |
| 16 | `JW` | [Jewellery Advertisements](categories/16-jewellery-advertisements/README.md) | 100 / 100 | 0 |
| 17 | `EC` | [E-commerce Product Videos](categories/17-ecommerce-product-videos/README.md) | 100 / 100 | 0 |
| 18 | `CB` | [Corporate and Business Promotions](categories/18-corporate-business/README.md) | 100 / 100 | 0 |
| 19 | `SS` | [Startup and SaaS Commercials](categories/19-startup-saas/README.md) | 100 / 100 | 0 |
| 20 | `EP` | [Educational Promotional Videos](categories/20-educational-promotional/README.md) | 100 / 100 | 0 |
| 21 | `CS` | [Cinematic Storytelling](categories/21-cinematic-storytelling/README.md) | 100 / 100 | 0 |
| 22 | `EH` | [Emotional and Heart-Touching Stories](categories/22-emotional-heart-touching/README.md) | 100 / 100 | 0 |
| 23 | `CE` | [Comedy and Entertainment](categories/23-comedy-entertainment/README.md) | 100 / 100 | 0 |
| 24 | `AA` | [Action and Adventure](categories/24-action-adventure/README.md) | 100 / 100 | 0 |
| 25 | `FS` | [Fantasy and Science Fiction](categories/25-fantasy-sci-fi/README.md) | 100 / 100 | 0 |
| 26 | `MH` | [Mythology and Historical Cinematics](categories/26-mythology-historical/README.md) | 100 / 100 | 0 |
| 27 | `HT` | [Horror and Thriller](categories/27-horror-thriller/README.md) | 100 / 100 | 0 |
| 28 | `RS` | [Romantic Storytelling](categories/28-romantic-storytelling/README.md) | 100 / 100 | 0 |
| 29 | `MV` | [Motivational Videos](categories/29-motivational-videos/README.md) | 100 / 100 | 0 |
| 30 | `DR` | [Documentary and Real-World Stories](categories/30-documentary-real-world/README.md) | 100 / 100 | 0 |
| 31 | `AC` | [AI Animation and Cartoon Videos](categories/31-ai-animation-cartoon/README.md) | 100 / 100 | 0 |
| 32 | `CG` | [3D Animation and CGI](categories/32-3d-animation-cgi/README.md) | 100 / 100 | 0 |
| 33 | `VX` | [AI VFX and Special Effects](categories/33-ai-vfx-special-effects/README.md) | 100 / 100 | 0 |
| 34 | `BA` | [Before-and-After Transformations](categories/34-before-after-transformations/README.md) | 100 / 100 | 0 |
| 35 | `IS` | [Impossible and Surreal Concepts](categories/35-impossible-surreal/README.md) | 100 / 100 | 0 |
| 36 | `FT` | [Futuristic Technology Videos](categories/36-futuristic-technology/README.md) | 100 / 100 | 0 |
| 37 | `NW` | [Nature and Wildlife Cinematics](categories/37-nature-wildlife/README.md) | 100 / 100 | 0 |
| 38 | `ES` | [Environment and Sustainability](categories/38-environment-sustainability/README.md) | 100 / 100 | 0 |
| 39 | `FL` | [Festival and Cultural Celebrations](categories/39-festival-cultural/README.md) | 100 / 100 | 0 |
| 40 | `WE` | [Wedding and Event Promotions](categories/40-wedding-event/README.md) | 100 / 100 | 0 |
| 41 | `MA` | [Music and Artist Promotions](categories/41-music-artist/README.md) | 100 / 100 | 0 |
| 42 | `PI` | [Podcast and Interview Videos](categories/42-podcast-interview/README.md) | 100 / 100 | 0 |
| 43 | `NP` | [News and Presenter Videos](categories/43-news-presenter/README.md) | 100 / 100 | 0 |
| 44 | `EE` | [Explainer and Educational Animations](categories/44-explainer-educational/README.md) | 100 / 100 | 0 |
| 45 | `PL` | [Professional Lifestyle Videos](categories/45-professional-lifestyle/README.md) | 100 / 100 | 0 |
| 46 | `RI` | [Realistic AI Human Identity Videos](categories/46-realistic-human-identity/README.md) | 100 / 100 | 0 |
| 47 | `ML` | [Multi-Location Personalised Videos](categories/47-multi-location-personalised/README.md) | 100 / 100 | 0 |
| 48 | `VC` | [Social Media Viral Challenges](categories/48-social-viral-challenges/README.md) | 100 / 100 | 0 |
| 49 | `SO` | [Seasonal and Occasion-Based Campaigns](categories/49-seasonal-occasion-campaigns/README.md) | 100 / 100 | 0 |
| 50 | `NG` | [Experimental and Next-Generation AI Filmmaking](categories/50-next-generation-filmmaking/README.md) | 100 / 100 | 0 |

---

## Model Compatibility

| Model | Primary Strengths | Detailed Guide |
| :--- | :--- | :--- |
| **Happy Wan** | Wan 2.1 / 2.2 I2V & T2V, Wan-VAE fidelity, MoE macro/micro refinement, negative prompts | [Model Matrix](data/model-compatibility.json) |
| **Seedance** | Multi-shot cross-cut consistency (2.0+), native audio-visual sync (2.5+), `@` multimodal tags | [Compatibility Docs](docs/model-compatibility.md) |
| **Kling** | Motion Control video driving, `Bind Face Subject`, Omni Reference, Start/End Frame interpolation | [Compatibility Docs](docs/model-compatibility.md) |

---

## AI Skills Installation & Usage

Reusable skills live in `skills/` following the `SKILL.md` Agent Skills standard:

- `viral-video-research`
- `ai-video-idea-generator`
- `professional-video-prompt-engineer`
- `happy-wan-prompt-optimizer`
- `seedance-prompt-optimizer`
- `kling-prompt-optimizer`
- `personal-identity-video-creator`
- `prompt-quality-auditor`

See [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md) for setup across Antigravity, Claude Code, Cursor, GitHub Copilot, OpenAI Codex, Gemini CLI, and general web chats.

---

## Roadmap

- **Phase 1 (Completed):** Repository architecture, 50-category taxonomy, templates, core docs, 8 AI skills, 5 starter concepts, automated validation scripts.
- **Phase 2 (Next):** Batch 1–5 expansion (Categories 01–05: 100 concepts each, developed in reviewed batches of 10–20).
- **Phase 3:** Remaining categories (06–50) + remaining 7 specialized skills (`voice-cloning-video-workflow`, `cinematic-camera-director`, `ai-video-troubleshooter`, etc.).
- **Phase 4:** Community model-testing verification across Happy Wan, Seedance, and Kling.

---

## Research, Privacy & License

- **Research Policy:** Inspired by real creative patterns, never copied. See [docs/research-methodology.md](docs/research-methodology.md).
- **Privacy & Consent:** Personal likeness (`@PERSON_REFERENCE`) and voice (`@VOICE_REFERENCE`) workflows require explicit consent. See [SECURITY.md](SECURITY.md).
- **License:** [MIT License](LICENSE) — Attribution: **AI Film Makers (AIFM)**.

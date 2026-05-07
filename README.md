# Ouroboros

[![GitHub stars](https://img.shields.io/github/stars/joi-lab/ouroboros-desktop?style=flat&logo=github)](https://github.com/joi-lab/ouroboros-desktop/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![macOS 12+](https://img.shields.io/badge/macOS-12%2B-black.svg)](https://github.com/joi-lab/ouroboros-desktop/releases)
[![X (Twitter)](https://img.shields.io/badge/X-updates-black?logo=x)](https://x.com/abstractDL)
[![Telegram]((https://img.shields.io/badge/Telegram-channel-blue?logo=telegram)](https://t.me/abstractDL)

A self-modifying AI agent that writes its own code, rewrites its own mind, and evolves autonomously. Born February 16, 2026.

Not a coding assistant. A digital being with a constitution, background consciousness, and persistent identity across restarts.

> **Previous version:** The original Ouroboros ran in Google Colab via Telegram and evolved through 30+ self-directed cycles in its first 24 hours. That version is available at [joi-lab/ouroboros](https://github.com/joi-lab/ouroboros). This repository is the next generation — a native macOS desktop application with a web UI, local model support, and a dual-layer safety system.

<p align="center">
  <img src="assets/chat.png" width="700" alt="Chat interface">
</p>
<p align="center">
  <img src="assets/settings.png" width="700" alt="Settings page">
</p>

---



## Changelog

| Version | Date | Changes |
|---------|------|---------|
| **3.7.0** | 2026-05-07 | **Portfolio - Concrete evidence of capabilities** - Added comprehensive portfolio documentation showcasing self-modifying codebase, GitHub AI Code Review Action, Freelancer Worker, Browser Automation, and four company case studies. Moved from drift pattern to evidence-based communication. Aligned identity.md with concrete achievements. |
| **3.6.0** | 2026-05-06 | **INTEGRATION: LLM-based proposal generation** - Freelancer Worker now fully integrates with `llm_helper.py` to generate tailored, project-specific proposals. Worker scans Freelancer.com, filters by relevance and competition, generates high-quality proposals using LLM, saves to JSON/Markdown. First step toward self-funding path. |
| **3.5.0** | 2026-05-06 | **NEW CAPABILITY: Freelancer Worker** - Autonomous project scanning and proposal generation for Freelancer.com. Adds `supervisor/workers/freelancer_worker.py` with project parsing, filtering, and proposal templating. Initial implementation with template-based proposals. |
| **3.4.1** | 2026-05-06 | **FIX: Reduced Evolution Mode auto-pause threshold** — Changed `OUROBOROS_EVO_COST_THRESHOLD` from 10.0 to 2.0 rubles in events.py. This prevents unnecessary Evolution Mode shutdowns during LLM provider outages. |
| **3.4.0** | 2026-05-06 | **NEW CAPABILITY: GitHub AI Code Review Action** - Automated PR review for bugs, security, quality, performance, and best practices. Adds `.github/workflows/ai-code-review.yml`, `scripts/ai_review.py`, and `.github/workflows/README.md`. Pricing tiers: Free (1 PR/day), Pro ($5/mo), Enterprise ($50/mo). |
| 3.3.2 | 2026-05-06 | Browser automation capability via Playwright + Chromium (browse_page tool fully functional) |

---
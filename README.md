#  oss-triage-bot

[![CI](https://github.com/borodatyth/oss-triage-bot/actions/workflows/ci.yml/badge.svg)](https://github.com/borodatyth/oss-triage-bot/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![OpenAI](https://img.shields.io/badge/Powered%20by-OpenAI-green.svg)](https://openai.com/)

**oss-triage-bot** is a lightweight, open-source tool designed to automate routine tasks in Open-Source projects using LLMs.

##  The Problem
Maintainers of small OSS projects spend precious hours on:
- Triaging new issues and answering questions already covered in the docs.
- Asking contributors to rewrite PRs because the description lacks context.
- Manually assigning tags and priorities.

##  The Solution
`oss-triage-bot` integrates into your GitHub repository via GitHub Actions and uses the OpenAI API to:
1. **Classify Issues**: Automatically determines if it's a bug, feature, or question. Suggests tags.
2. **Generate PR Context**: If a contributor leaves an empty description, the bot analyzes the code diff and generates a clear summary.
3. **Find Duplicates**: Alerts the maintainer if a new issue resembles an existing one.

##  How it Works
1. A user creates an Issue or Pull Request.
2. GitHub Action triggers `oss-triage-bot`.
3. The bot sends the text and metadata to the OpenAI API with a system prompt.
4. The bot leaves a comment with the analysis and assigns labels.

##  Installation & Usage
1. Copy `.github/workflows/triage.yml` to your repository.
2. Add `OPENAI_API_KEY` to your repository secrets.
3. Done! The bot will start working on the next issue.

##  Roadmap
- [x] Basic Issue classification.
- [x] PR context generation, risk assessment, and review checklist.
- [x] Reusable Composite GitHub Action (`action.yml`).
- [x] Unit tests and CI pipeline.
- [ ] FAQ generation based on project Wiki.
- [ ] Codex Security integration for dependency and patch scanning.
- [ ] Web dashboard for prompt customization.

##  Contributing
We welcome contributors! Please read `CONTRIBUTING.md` before creating a PR.

##  License
This project is licensed under the MIT License.

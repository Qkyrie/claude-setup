# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Claude Code plugin marketplace (`qkyrie-plugins`) that distributes custom skills and agents. Plugins are installed via `/plugin marketplace add Qkyrie/claude-setup`.

## Repository Structure

- `.claude-plugin/marketplace.json` — marketplace metadata and plugin registry
- `plugins/<name>/` — each plugin lives here with its own `.claude-plugin/plugin.json`
- `plugins/<name>/skills/<skill>/SKILL.md` — skill definition (frontmatter + execution steps)
- `plugins/<name>/skills/<skill>/prompts/` — agent prompt files

## Adding a New Plugin

1. Create `plugins/<name>/.claude-plugin/plugin.json` with name, description, version, author
2. Add skills under `plugins/<name>/skills/<skill-name>/` with a `SKILL.md`
3. Register the plugin in `.claude-plugin/marketplace.json` under the `plugins` array
4. Commit and push

## Architecture: Bug-Hunt Plugin

The `bug-hunt` skill uses a 3-agent adversarial pipeline, each running as an isolated subagent:

1. **Hunter** — exhaustive code scanner, produces scored bug findings
2. **Skeptic** — independent verifier that challenges findings using risk-based EV calculation
3. **Referee** — final arbiter that reads code independently and makes judgment calls

Key design constraint: agents run in **context isolation** (separate subagents) so they cannot influence each other. The orchestrator in `SKILL.md` passes only structured data between stages.

## Conventions

- Skill definitions use YAML frontmatter in `SKILL.md` for metadata (name, description, argument-hint, disable-model-invocation)
- Agent prompts are standalone markdown files in `prompts/` — they should be self-contained with scoring rules and output format specifications
- `${CLAUDE_SKILL_DIR}` is used to reference files relative to the skill directory at runtime
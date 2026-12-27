# Awesome Open AI

> A curated list of open source AI tools to do anything.

Tools marked *source-available* publish their code, but their license restricts some uses. Check it before you rely on them.

Find what you want to do, then pick a tool. To add one, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Contents

- [Chat and Assistants](#chat-and-assistants)
- [Running Models](#running-models)
- [Training and Fine-Tuning](#training-and-fine-tuning)
- [Agents and Automation](#agents-and-automation)
- [Coding](#coding)
- [Search and Retrieval](#search-and-retrieval)
- [Memory and Context](#memory-and-context)
- [Images](#images)
- [Video](#video)
- [Safety and Security](#safety-and-security)
- [Awesome Lists](#awesome-lists)

## Chat and Assistants

- [Hermes Agent](https://github.com/NousResearch/hermes-agent) - Personal agent for your laptop or server that remembers preferences, turns complex tasks into reusable skills and works with any model. `MIT`
- [LearnHarness](https://github.com/amosblomqvist/learnharness) - Desktop tutor that uses AI models to assess what you know, then teaches and drills difficult subjects, keeping a local knowledge graph. `AGPL-3.0`
- [Nod](https://github.com/n8n-io/nod) - Personal agent with its own computer and browser that does errands across email, calendar and websites, asking approval before acting for you. `Apache-2.0`
- [OpenClaw](https://github.com/openclaw/openclaw) - Personal AI assistant that runs on your own devices and works through chat apps such as WhatsApp, Telegram, Slack and Discord. `MIT`

## Running Models

- [9Router](https://github.com/decolua/9router) - Local proxy that connects coding tools to many model providers, falling back when quotas run out and compressing tool output. `MIT`
- [OmniRoute](https://github.com/cheaper-inference/OmniRoute) - Self-hosted gateway offering one OpenAI-compatible endpoint across many model providers and free tiers, with automatic fallback and quota tracking. `MIT`

## Training and Fine-Tuning

- [Unsloth](https://github.com/unslothai/unsloth) - Runs and trains LLMs, diffusion and audio models on your own hardware, through a desktop app for Windows, macOS and Linux. `Apache-2.0`

## Agents and Automation

- [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) - Self-hostable platform where specialist AI agents handle research, content, sales and recurring work across connected apps. `PolyForm Shield and MIT` (source-available)
- [CrewAI](https://github.com/crewAIInc/crewAI) - Python framework for building teams of role-based AI agents and event-driven workflows. `MIT`
- [DeerFlow](https://github.com/bytedance/deer-flow) - Agent harness that researches, codes and creates over long tasks, coordinating sub-agents with memory, sandboxes and extensible skills. `MIT`
- [Dify](https://github.com/langgenius/dify) - Self-hostable workspace for building and publishing AI agents, chatbots, workflows and document question-answering apps with many model providers. `Dify Open Source License` (source-available)
- [Harness²](https://github.com/google-research/harness2) - Research framework that improves an agent's prompts, tools, memory and skills from trial runs, without changing model weights. `Apache-2.0`
- [Letta](https://github.com/letta-ai/letta-code) - Runs agents that keep memory across sessions and rewrite their own context to improve, from a terminal, server or chat apps. `Apache-2.0`
- [n8n](https://github.com/n8n-io/n8n) - Self-hostable platform for building AI agents and automated workflows on a visual canvas, with custom code and app integrations. `Sustainable Use License` (source-available)
- [Paperclip](https://github.com/paperclipai/paperclip) - Self-hosted web app that organizes AI agents into teams with goals, tasks, budgets and approvals, using the agents you bring. `MIT`
- [Ruflo](https://github.com/ruvnet/ruflo) - Adds multi-agent swarms, shared memory, hooks and MCP tools to Claude Code, Codex and other MCP clients. `MIT`

## Coding

- [Cline](https://github.com/cline/cline) - Coding agent for IDEs, terminal and desktop that edits files and runs commands, also available as an SDK. `Apache-2.0`
- [Codex CLI](https://github.com/openai/codex) - OpenAI's coding agent that runs locally in your terminal. `Apache-2.0`
- [ECC](https://github.com/affaan-m/ECC) - Adds agents, skills, hooks, memory and security scanning to Claude Code, Codex and other coding agents. `MIT`
- [Elephant Goldfish Model](https://github.com/google/elephant-goldfish-model) - Plugin for coding assistants that drafts software designs with project context, then has fresh-context reviewers find blind spots. `Apache-2.0`
- [Graphify](https://github.com/Graphify-Labs/graphify) - Turns a codebase and its documents into a queryable knowledge graph for AI coding assistants, parsing code locally. `Apache-2.0`
- [herdr](https://github.com/herdrdev/herdr) - Terminal runtime that keeps coding agents running in the background and shows which are working, blocked or idle. `Apache-2.0`
- [OmO](https://github.com/code-yeongyu/oh-my-openagent) - Terminal coding agent that splits large jobs across parallel agents and models, checks results and remembers past work. `Sustainable Use License` (source-available)
- [OpenChamber](https://github.com/openchamber/openchamber) - Runs and coordinates multiple AI coding agents on your own machines, from desktop, web, mobile or VS Code. `MIT`
- [OpenCode](https://github.com/anomalyco/opencode) - AI coding agent that reads and edits your codebase, available as a command-line tool and desktop app. `MIT`
- [OpenHands](https://github.com/OpenHands/OpenHands) - Self-hosted control center that runs and automates coding agents locally, in Docker or on remote servers, with any model. `MIT`
- [Orca](https://github.com/stablyai/orca) - Runs Claude Code, Codex and other coding agents in parallel Git worktrees, with desktop and mobile apps and remote machine support. `MIT`
- [Pi](https://github.com/earendil-works/pi) - Minimal terminal coding agent you extend with extensions, skills and themes, also usable through RPC or a TypeScript SDK. `MIT`
- [T3 Code](https://github.com/pingdotgg/t3code) - Controls coding agents such as Claude Code and Codex on your machines, from desktop, web or phone. `MIT`
- [Zed](https://github.com/zed-industries/zed) - Code editor with a built-in AI agent, edit prediction and support for external coding agents, using hosted or local models. `GPL-3.0-or-later`

## Search and Retrieval

- [RAGFlow](https://github.com/infiniflow/ragflow) - Self-hostable retrieval-augmented generation engine that parses documents, spreadsheets and scans, then answers questions with traceable citations. `Apache-2.0`

## Memory and Context

- [Claude-Mem](https://github.com/thedotmack/claude-mem) - Records notes while coding agents such as Claude Code work, then brings relevant context into later sessions. `Apache-2.0`
- [Cognee](https://github.com/topoteretes/cognee) - Python library that turns documents, code and conversations into a self-hosted knowledge graph that serves as long-term memory for agents. `Apache-2.0`
- [Graphiti](https://github.com/getzep/graphiti) - Python framework that builds knowledge graphs for AI agents from conversations and data, tracking how facts change over time. `Apache-2.0`
- [Headroom](https://github.com/headroomlabs-ai/headroom) - Compresses tool outputs, logs, files and chat history locally to cut LLM input tokens, as a library, proxy or MCP server. `Apache-2.0`
- [Hindsight](https://github.com/hindsightai/hindsight) - Memory server for AI agents that stores, recalls and reflects on experience so they learn over time. `MIT`
- [Mem0](https://github.com/mem0ai/mem0) - Adds long-term memory to AI assistants and agents, remembering user preferences and past interactions across sessions. `Apache-2.0`
- [OpenViking](https://github.com/volcengine/OpenViking) - Self-hostable database that stores AI agents' memories, documents and skills as a browsable virtual filesystem with semantic search. `AGPL-3.0`

## Images

- [OpenDesign](https://github.com/nexu-io/open-design) - Creates prototypes, websites, slides, images and videos from written briefs, using your coding agent or API key in a local-first workspace. `Apache-2.0`

## Video

- [HyperFrames](https://github.com/heygen-com/hyperframes) - Turns HTML, CSS and media into deterministic MP4 videos, through a CLI or skills for AI coding agents. `Apache-2.0`
- [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) - Lets your AI coding assistant produce videos from plain-language prompts, handling research, script, assets, editing and rendering. `AGPL-3.0`
- [Remotion](https://github.com/remotion-dev/remotion) - Makes videos with React code, a visual editor or coding agents, and renders them in batches on your own infrastructure. `Remotion License` (source-available)
- [YouTube Agent Skill](https://github.com/Jakeschincariol/youtube-agent-skill) - Claude skills for YouTube channels that write scripts and titles, plan edits, cut Shorts and analyze audience retention. `MIT`

## Safety and Security

- [Strix](https://github.com/usestrix/strix) - AI agents that penetration test your application from the command line, confirm vulnerabilities with proofs of concept and suggest fixes. `Apache-2.0`

## Awesome Lists

- [Agentic Awesome Skills](https://github.com/sickn33/agentic-awesome-skills) - Library of installable instruction files that teach AI coding agents repeatable tasks, with a CLI and MCP server for finding them. `MIT AND CC-BY-4.0`
- [Anthropic Skills](https://github.com/anthropics/skills) - Example instruction folders that teach Claude tasks such as editing office documents, designing and testing web apps, plus the Agent Skills specification. `Apache-2.0`
- [Awesome LLM Apps](https://github.com/Shubhamsaboo/awesome-llm-apps) - Collection of runnable templates for AI agents, agent skills and retrieval-augmented generation apps using hosted or open-source models. `Apache-2.0`
- [Obsidian Skills](https://github.com/obsidianmd/obsidian-skills) - Agent skills that teach coding agents and assistants to work with Obsidian notes, Markdown, Bases and JSON Canvas files. `MIT`
- [The Agency](https://github.com/msitarzewski/agency-agents) - Collection of specialist AI agent definitions for engineering, marketing and other roles, installable into Claude Code, Cursor, Codex and more. `MIT`

## License

The list is released under [CC0 1.0](LICENSE). Each listed tool has its own license.

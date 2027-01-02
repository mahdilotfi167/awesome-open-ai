# Awesome Open AI [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

<p align="center">
  <img src="assets/banner.svg" alt="Open source AI tools to do anything, with every license shown" width="640">
</p>

> Open source AI tools and recipes to do anything.

[Browse tools](#contents) to check their licenses at a glance, or [explore recipes](recipes/README.md) to see how they work together.

- **Source you can read.** Every tool publishes its code. Closed products are left out.
- **Honest licensing.** Each entry shows its license. Tools that restrict some uses are marked *source-available*.
- **Plain descriptions.** One sentence on what the tool does, without marketing.

Missing something? [Suggest a tool](https://github.com/mahdilotfi167/awesome-open-ai/issues/new?template=suggest-tool.yml). If the list saves you time, a star helps others find it.

## Recipes

Start with a working example brief, then adapt the prompts to your project. These first recipes are drafts awaiting hands-on testing.

- [Build a responsive landing page](recipes/coding/landing-page.md) with Taste Skill, Anthropic Frontend Design and Vercel Web Interface Guidelines.
- [Improve form errors](recipes/coding/form-errors.md) so people can find and fix invalid fields.
- [Write a useful empty state](recipes/coding/empty-state.md) that points people to their first action.

## Contents

- [Chat and Assistants](#chat-and-assistants)
- [Running Models](#running-models)
- [Training and Fine-Tuning](#training-and-fine-tuning)
- [Agents and Automation](#agents-and-automation)
- [Coding](#coding)
- [Search and Retrieval](#search-and-retrieval)
- [Memory and Context](#memory-and-context)
- [Documents and Data](#documents-and-data)
- [Images](#images)
- [Video](#video)
- [Speech](#speech)
- [Safety and Security](#safety-and-security)
- [Awesome Lists](#awesome-lists)

## Chat and Assistants

- [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) - Desktop and self-hosted app for chatting with your documents and running AI agents, using local or cloud models. `MIT`
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) - Personal agent for your laptop or server that remembers preferences, turns complex tasks into reusable skills and works with any model. `MIT`
- [LearnHarness](https://github.com/amosblomqvist/learnharness) - Desktop tutor that uses AI models to assess what you know, then teaches and drills difficult subjects, keeping a local knowledge graph. `AGPL-3.0`
- [LibreChat](https://github.com/LibreChat-AI/LibreChat) - Self-hosted chat app that brings multiple AI providers into one interface, with multi-user access and a visual agent builder. `MIT`
- [Nod](https://github.com/n8n-io/nod) - Personal agent with its own computer and browser that does errands across email, calendar and websites, asking approval before acting for you. `Apache-2.0`
- [Open WebUI](https://github.com/open-webui/open-webui) - Self-hosted web chat interface for local models through Ollama and for OpenAI-compatible APIs. `Open WebUI License` (source-available)
- [OpenClaw](https://github.com/openclaw/openclaw) - Personal AI assistant that runs on your own devices and works through chat apps such as WhatsApp, Telegram, Slack and Discord. `MIT`
- [OpenWork](https://github.com/different-ai/openwork) - Desktop app where AI agents work on your own files with any model, with skills and MCP servers teams can share. `MIT`

## Running Models

- [9Router](https://github.com/decolua/9router) - Local proxy that connects coding tools to many model providers, falling back when quotas run out and compressing tool output. `MIT`
- [llmfit](https://github.com/AlexsJones/llmfit) - Terminal tool that detects your CPU, GPU and memory and recommends language models and quantizations that fit your hardware. `MIT`
- [OmniRoute](https://github.com/cheaper-inference/OmniRoute) - Self-hosted gateway offering one OpenAI-compatible endpoint across many model providers and free tiers, with automatic fallback and quota tracking. `MIT`

## Training and Fine-Tuning

- [autoresearch](https://github.com/karpathy/autoresearch) - Lets an AI agent repeatedly edit and test LLM training code on one NVIDIA GPU, keeping changes that improve results. `MIT`
- [LLaMA Factory](https://github.com/hiyouga/LlamaFactory) - Fine-tunes language and vision-language models from the command line or a web interface, with full training and parameter-efficient methods like LoRA. `Apache-2.0`
- [Unsloth](https://github.com/unslothai/unsloth) - Runs and trains LLMs, diffusion and audio models on your own hardware, through a desktop app for Windows, macOS and Linux. `Apache-2.0`

## Agents and Automation

- [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) - Self-hostable platform where specialist AI agents handle research, content, sales and recurring work across connected apps. `PolyForm Shield and MIT` (source-available)
- [AutoResearchClaw](https://github.com/aiming-lab/AutoResearchClaw) - Turns a research topic into a draft paper by surveying literature, running sandboxed experiments and compiling results, with optional human checkpoints. `MIT`
- [CrewAI](https://github.com/crewAIInc/crewAI) - Python framework for building teams of role-based AI agents and event-driven workflows. `MIT`
- [DeerFlow](https://github.com/bytedance/deer-flow) - Agent harness that researches, codes and creates over long tasks, coordinating sub-agents with memory, sandboxes and extensible skills. `MIT`
- [Dify](https://github.com/langgenius/dify) - Self-hostable workspace for building and publishing AI agents, chatbots, workflows and document question-answering apps with many model providers. `Dify Open Source License` (source-available)
- [Harness²](https://github.com/google-research/harness2) - Research framework that improves an agent's prompts, tools, memory and skills from trial runs, without changing model weights. `Apache-2.0`
- [LangChain](https://github.com/langchain-ai/langchain) - Python framework for building agents and LLM applications, with interchangeable models, tools, vector stores and many integrations. `MIT`
- [Langflow](https://github.com/langflow-ai/langflow) - Visual builder for AI agents and workflows, customizable in Python, that serves each flow as an API or MCP tool. `MIT`
- [LangGraph](https://github.com/langchain-ai/langgraph) - Low-level Python framework for long-running, stateful agents, with resumable execution, memory and human approval steps. `MIT`
- [Letta](https://github.com/letta-ai/letta-code) - Runs agents that keep memory across sessions and rewrite their own context to improve, from a terminal, server or chat apps. `Apache-2.0`
- [n8n](https://github.com/n8n-io/n8n) - Self-hostable platform for building AI agents and automated workflows on a visual canvas, with custom code and app integrations. `Sustainable Use License` (source-available)
- [Novu](https://github.com/novuhq/novu) - Messaging infrastructure that lets AI agents receive and reply to messages across email, Slack, Telegram and other channels through one API. `MIT`
- [Orkas](https://github.com/Orkas-AI/Orkas) - Local-first desktop workspace that coordinates specialist AI agents to turn project goals and files into reports, slide decks, and other deliverables. `MIT`
- [Paperclip](https://github.com/paperclipai/paperclip) - Self-hosted web app that organizes AI agents into teams with goals, tasks, budgets and approvals, using the agents you bring. `MIT`
- [Ruflo](https://github.com/ruvnet/ruflo) - Adds multi-agent swarms, shared memory, hooks and MCP tools to Claude Code, Codex and other MCP clients. `MIT`
- [Suparagent](https://github.com/Anil-matcha/suparagent) - Desktop and self-hosted workspace for running teams of AI agents with shared project files, recurring tasks and approval controls. `Apache-2.0`

## Coding

- [Agent Skills](https://github.com/addyosmani/agent-skills) - Skills and slash commands that guide coding agents through specification, planning, building, testing, review and shipping. `MIT`
- [Aider](https://github.com/Aider-AI/aider) - Terminal pair programmer that maps your codebase, edits files with local or hosted language models and commits changes to Git. `Apache-2.0`
- [Archify](https://github.com/tt-a1i/archify) - Agent skill that turns ideas, plans or codebases into interactive diagrams and one-page HTML explainers. `Apache-2.0`
- [Claw Code](https://github.com/ultraworkers/claw-code) - Rust command-line coding agent harness, built from source and maintained by AI agents as an experimental exhibit. `MIT`
- [Cline](https://github.com/cline/cline) - Coding agent for IDEs, terminal and desktop that edits files and runs commands, also available as an SDK. `Apache-2.0`
- [CodeGraph](https://github.com/colbymchenry/codegraph) - Indexes your codebase into a local knowledge graph that coding agents query for source, call paths and change impact. `MIT`
- [Codex CLI](https://github.com/openai/codex) - OpenAI's coding agent that runs locally in your terminal. `Apache-2.0`
- [Colab-mcp](https://github.com/googlecolab/colab-mcp) - Local MCP server that connects a coding agent to a Google Colab notebook session open in your browser. `Apache-2.0`
- [Continue](https://github.com/continuedev/continue) - Coding agent for the terminal, VS Code and JetBrains IDEs, available as a final release with no active maintenance. `Apache-2.0`
- [ECC](https://github.com/affaan-m/ECC) - Adds agents, skills, hooks, memory and security scanning to Claude Code, Codex and other coding agents. `MIT`
- [Elephant Goldfish Model](https://github.com/google/elephant-goldfish-model) - Plugin for coding assistants that drafts software designs with project context, then has fresh-context reviewers find blind spots. `Apache-2.0`
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) - Terminal coding agent that reads and edits codebases, maintained for organizations using Gemini Code Assist on Google Cloud. `Apache-2.0`
- [Graphify](https://github.com/Graphify-Labs/graphify) - Turns a codebase and its documents into a queryable knowledge graph for AI coding assistants, parsing code locally. `Apache-2.0`
- [herdr](https://github.com/herdrdev/herdr) - Terminal runtime that keeps coding agents running in the background and shows which are working, blocked or idle. `Apache-2.0`
- [Impeccable](https://github.com/pbakaus/impeccable) - Skills and commands that help coding agents design, critique and audit user interfaces, with rule-based checks for generic designs. `Apache-2.0`
- [OmO](https://github.com/code-yeongyu/oh-my-openagent) - Terminal coding agent that splits large jobs across parallel agents and models, checks results and remembers past work. `Sustainable Use License` (source-available)
- [OpenChamber](https://github.com/openchamber/openchamber) - Runs and coordinates multiple AI coding agents on your own machines, from desktop, web, mobile or VS Code. `MIT`
- [OpenCode](https://github.com/anomalyco/opencode) - AI coding agent that reads and edits your codebase, available as a command-line tool and desktop app. `MIT`
- [OpenHands](https://github.com/OpenHands/OpenHands) - Self-hosted control center that runs and automates coding agents locally, in Docker or on remote servers, with any model. `MIT`
- [Orca](https://github.com/stablyai/orca) - Runs Claude Code, Codex and other coding agents in parallel Git worktrees, with desktop and mobile apps and remote machine support. `MIT`
- [Pi](https://github.com/earendil-works/pi) - Minimal terminal coding agent you extend with extensions, skills and themes, also usable through RPC or a TypeScript SDK. `MIT`
- [Ponytail](https://github.com/DietrichGebert/ponytail) - Prompt and plugin that makes coding agents write only the code a task needs, reusing what already exists. `MIT`
- [REA](https://github.com/morluto/rea) - Lets coding agents reverse engineer apps, websites and native binaries locally, returning evidence, through MCP or a command line. `MIT`
- [React Bits](https://github.com/DavidHDev/react-bits) - Animated React component library with a built-in skill that helps coding agents choose, install and combine UI components and backgrounds. `MIT + Commons Clause License Condition v1.0` (source-available)
- [scroll-world](https://github.com/oso95/scroll-world) - Agent skill that builds landing pages from brand briefs using AI-generated scenes and a continuous camera flight controlled by scrolling. `MIT`
- [Spec Kit](https://github.com/github/spec-kit) - Gives AI coding agents structured processes and templates for spec-driven development, bug fixing and idea assessment. `MIT`
- [Superpowers](https://github.com/obra/superpowers) - Skills that make coding agents agree a design and plan first, then build with test-driven development and review. `MIT`
- [T3 Code](https://github.com/pingdotgg/t3code) - Controls coding agents such as Claude Code and Codex on your machines, from desktop, web or phone. `MIT`
- [Taste Skill](https://github.com/Leonxlnx/taste-skill) - Agent skills that help coding agents design websites and dashboards, write their copy and check results in a browser. `MIT`
- [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) - Skill that helps coding agents design interfaces using searchable styles, color palettes, font pairings and framework guidelines. `MIT`
- [Zed](https://github.com/zed-industries/zed) - Code editor with a built-in AI agent, edit prediction and support for external coding agents, using hosted or local models. `GPL-3.0-or-later`

## Search and Retrieval

- [Firecrawl](https://github.com/firecrawl/firecrawl) - Scrapes and crawls websites into clean Markdown for AI agents, running locally, self-hosted or through a hosted API. `AGPL-3.0`
- [Open Notebook](https://github.com/lfnovo/open-notebook) - Self-hosted research notebook that answers questions with citations from your sources and turns them into podcasts with multiple speakers. `MIT`
- [RAGFlow](https://github.com/infiniflow/ragflow) - Self-hostable retrieval-augmented generation engine that parses documents, spreadsheets and scans, then answers questions with traceable citations. `Apache-2.0`
- [SurfSense](https://github.com/MODSetter/SurfSense) - Desktop research assistant that indexes documents locally and lets you search, analyze and edit them with local or hosted models. `Apache-2.0`

## Memory and Context

- [Caveman](https://github.com/JuliusBrussee/caveman) - Skills and a local proxy that make coding agents answer briefly and read smaller tool output, saving tokens. `Apache-2.0`
- [Claude-Mem](https://github.com/thedotmack/claude-mem) - Records notes while coding agents such as Claude Code work, then brings relevant context into later sessions. `Apache-2.0`
- [Cognee](https://github.com/topoteretes/cognee) - Python library that turns documents, code and conversations into a self-hosted knowledge graph that serves as long-term memory for agents. `Apache-2.0`
- [Graphiti](https://github.com/getzep/graphiti) - Python framework that builds knowledge graphs for AI agents from conversations and data, tracking how facts change over time. `Apache-2.0`
- [Headroom](https://github.com/headroomlabs-ai/headroom) - Compresses tool outputs, logs, files and chat history locally to cut LLM input tokens, as a library, proxy or MCP server. `Apache-2.0`
- [Hindsight](https://github.com/hindsightai/hindsight) - Memory server for AI agents that stores, recalls and reflects on experience so they learn over time. `MIT`
- [Mem0](https://github.com/mem0ai/mem0) - Adds long-term memory to AI assistants and agents, remembering user preferences and past interactions across sessions. `Apache-2.0`
- [OpenViking](https://github.com/volcengine/OpenViking) - Self-hostable database that stores AI agents' memories, documents and skills as a browsable virtual filesystem with semantic search. `AGPL-3.0`
- [RTK](https://github.com/rtk-ai/rtk) - Command-line tool that filters shell output before coding agents read it, saving input tokens and tracking the savings locally. `Apache-2.0 and Business Source License 1.1` (source-available)
- [TOON](https://github.com/toon-format/toon) - TypeScript library and CLI that convert JSON into a compact, lossless format designed to use fewer tokens in LLM prompts. `MIT`

## Documents and Data

- [OXR](https://github.com/SoMarkAI/OXR) - Locally runnable document parser that converts PDFs and images to Markdown or JSON, preserving layout information for elements such as tables and formulas. `OXR Open Source License` (source-available)
- [TradingAgents](https://github.com/TauricResearch/TradingAgents) - Terminal agent for financial research that analyzes filings, market data and news with specialist agents and cites its figures. `Apache-2.0`

## Images

- [Anatomy](https://github.com/wheresryan22/anatomy) - Agent skill that explains technical concepts with interactive isometric illustrations, using SVG and optional WebGL effects. `MIT`
- [ComfyUI](https://github.com/Comfy-Org/ComfyUI) - Node-graph interface and API for running diffusion models locally to generate images, video, audio and 3D. `GPL-3.0`
- [Diagram Design](https://github.com/cathrynlavery/diagram-design) - Agent skill that turns plain-language requests into self-contained HTML and SVG diagrams, with optional styling to match your brand. `MIT`
- [Logo Design Skill](https://github.com/kaankiziltug/logo-design-skill) - Guides AI agents from a brand brief to tested SVG logo concepts, then exports brand guidelines and icons for the selected design. `MIT`
- [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) - Connects AI assistants to Blender through an add-on and MCP server so they can create and edit 3D scenes from prompts. `GPL-3.0-or-later`
- [Open Generative AI](https://github.com/Anil-matcha/Open-Generative-AI) - Self-hostable studio for generating images and videos with hosted models or, in the desktop app, supported local models. `MIT`
- [OpenDesign](https://github.com/nexu-io/open-design) - Creates prototypes, websites, slides, images and videos from written briefs, using your coding agent or API key in a local-first workspace. `Apache-2.0`
- [Sculta](https://github.com/wrong-nebula/sculta) - Turns short scripts from AI agents into validated 3D models, preview images and CAD exports through a command-line tool or MCP server. `MIT`

## Video

- [Explainer Video](https://github.com/doorlessai/explainer-video) - Agent skill that turns prompts into animated explainer videos using code-based templates and renders them locally as MP4s. `MIT`
- [HyperFrames](https://github.com/heygen-com/hyperframes) - Turns HTML, CSS and media into deterministic MP4 videos, through a CLI or skills for AI coding agents. `Apache-2.0`
- [Manim](https://github.com/ManimCommunity/manim) - Python library that renders precise mathematical and explanatory animations from code. `MIT`
- [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) - Lets your AI coding assistant produce videos from plain-language prompts, handling research, script, assets, editing and rendering. `AGPL-3.0`
- [Remotion](https://github.com/remotion-dev/remotion) - Makes videos with React code, a visual editor or coding agents, and renders them in batches on your own infrastructure. `Remotion License` (source-available)
- [YouTube Agent Skill](https://github.com/Jakeschincariol/youtube-agent-skill) - Claude skills for YouTube channels that write scripts and titles, plan edits, cut Shorts and analyze audience retention. `MIT`

## Speech

- [LiveKit](https://github.com/livekit/livekit) - Self-hostable WebRTC server that carries real-time audio, video and data between people, devices and AI agents. `Apache-2.0`
- [LiveKit Agents](https://github.com/livekit/agents) - Python framework for building real-time voice and multimodal agents, with pluggable speech services, turn detection and telephony integration. `Apache-2.0`
- [Pipecat](https://github.com/pipecat-ai/pipecat) - Python framework for building real-time voice and multimodal agents from composable pipelines for speech recognition, language models and speech synthesis. `BSD-2-Clause`
- [tinyasr](https://github.com/dkaraush/tinyasr) - Lightweight speech recognition library with small quantized models covering 75 languages, running on mobile, desktop and in the browser. `Apache-2.0`
- [Whisper](https://github.com/openai/whisper) - Transcribes speech in many languages, identifies the language and translates it into English, as a command line tool or Python library. `MIT`

## Safety and Security

- [Strix](https://github.com/usestrix/strix) - AI agents that penetration test your application from the command line, confirm vulnerabilities with proofs of concept and suggest fixes. `Apache-2.0`

## Awesome Lists

- [Agentic Awesome Skills](https://github.com/sickn33/agentic-awesome-skills) - Library of installable instruction files that teach AI coding agents repeatable tasks, with a CLI and MCP server for finding them. `MIT AND CC-BY-4.0`
- [Anthropic Skills](https://github.com/anthropics/skills) - Example instruction folders that teach Claude tasks such as editing office documents, designing and testing web apps, plus the Agent Skills specification. `Apache-2.0`
- [Awesome Agentic Patterns](https://github.com/nibzard/awesome-agentic-patterns) - Catalog of AI agent design patterns with examples for orchestration, memory, feedback loops, evaluation and tool use. `Apache-2.0`
- [Awesome Design Skills](https://github.com/bergside/awesome-design-skills) - Registry of paired design guides and skills that give coding agents rules for typography, components and accessibility. `MIT`
- [Awesome DESIGN.md](https://github.com/VoltAgent/awesome-design-md) - Collection of design system files modeled on popular websites, which coding agents follow to build matching interfaces. `MIT`
- [Awesome LLM Apps](https://github.com/Shubhamsaboo/awesome-llm-apps) - Collection of runnable templates for AI agents, agent skills and retrieval-augmented generation apps using hosted or open-source models. `Apache-2.0`
- [Awesome MCP Servers](https://github.com/punkpeye/awesome-mcp-servers) - Directory of self-hostable Model Context Protocol servers, grouped by the tools and data they connect to AI assistants. `MIT`
- [Claude Code Best Practice](https://github.com/shanraisshan/claude-code-best-practice) - Collection of Claude Code tips, feature references, example configurations and development workflows. `MIT`
- [Obsidian Skills](https://github.com/obsidianmd/obsidian-skills) - Agent skills that teach coding agents and assistants to work with Obsidian notes, Markdown, Bases and JSON Canvas files. `MIT`
- [prompts.chat](https://github.com/f/prompts.chat) - Community library of prompts for AI chat models, browsable online or self-hosted as your own private library. `MIT and CC0-1.0`
- [Skills For Designers and Engineers](https://github.com/emilkowalski/skills) - Emil Kowalski’s skills for coding agents to polish interfaces, audit existing motion and build animations and gestures. `MIT`
- [Skills for Real Engineers](https://github.com/mattpocock/skills) - Matt Pocock's small, adaptable agent skills for clarifying plans, writing specs, test-driven development, debugging and code review. `MIT`
- [The Agency](https://github.com/msitarzewski/agency-agents) - Collection of specialist AI agent definitions for engineering, marketing and other roles, installable into Claude Code, Cursor, Codex and more. `MIT`
- [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills) - Vercel's skills for coding agents, covering React and React Native practices, interface and writing reviews, and Vercel deployment and optimization. `MIT`

## Contributing

Suggestions and corrections are welcome. Read the [contribution guidelines](CONTRIBUTING.md) first.

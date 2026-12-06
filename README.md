# Agentic Coding Fundamentals

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT"></a>
  <a href="https://zazencodes.com/courses/agentic-coding-fundamentals"><img src="https://img.shields.io/badge/course-zazencodes.com-black" alt="Course on zazencodes.com"></a>
  <a href="https://www.skool.com/zazencodes-agentic-coding-club-7823"><img src="https://img.shields.io/badge/community-Agentic%20Coding%20Club-111111" alt="ZazenCodes Agentic Coding Club"></a>
</p>

Companion repository for **Agentic Coding Fundamentals** by ZazenCodes.

How to access the course:

- **Website:** [zazencodes.com/courses/agentic-coding-fundamentals](https://zazencodes.com/courses/agentic-coding-fundamentals) — The best learning experience with my course. One-time lifetime access (including future lessons), plus open access to the course introduction video and previews.

- **Skool:** [ZazenCodes Agentic Coding Club on Skool](https://www.skool.com/zazencodes-agentic-coding-club-7823) — Full course in the Skool classroom. Month-to-month access to this and other courses in rotation + live weekly calls.

## How to use this course (and this repo)

1. **Apply ideas to your own code.** There are no fake homework exercises or toy capstone projects here. When something in a lesson clicks, write it down and try it on a project you actually care about.
2. **Focus on the mental models.** Models, flags, and defaults change every few weeks, so the lessons aim for foundations that hold up across harnesses — whether you live in the terminal (Claude Code, Codex, Pi) or work inside an editor or desktop app.
3. **Follow the primary sources.** Every lesson links back to the papers, engineering posts, and docs behind it. Learn from multiple builders, test ideas against your own workflow, and keep what works.

## Course map

### Part 1 — The fundamentals

Tool-agnostic mental models and practical workflows that apply to any coding agent.

| Section | Lessons |
| --- | --- |
| **1. How coding agents work** | [01 · Language models](#01--language-models) · [02 · The agent loop](#02--the-agent-loop) · [03 · Harness extensions and permissions](#03--harness-extensions-and-permissions) · [04 · Context](#04--context) |
| **2. Planning** | [05 · Planning a change](#05--planning-a-change) · [06 · Specs and decisions](#06--specs-and-decisions) |
| **3. Building and verification** | [07 · Building](#07--building) · [08 · Verification](#08--verification) |

### Part 2 — Hands-on with my system

Coming next as the course expands — covering Alex's daily tools, file and skill setup, and multi-agent interoperability:

- **4. My tools** — terminal, editor, and workflow setup
- **5. My system** — instructions, skills, MCP, and explicit context/memory control
- **6. Working across agents** — running Claude Code, Codex, and Pi side by side

As Part 2 lessons and hands-on demos ship, their open-source examples and configs will be added to this repository.

## Alex's public setup

Several tools and repos appear on screen during the lessons and form the public parts of Alex's setup:

| Project | What it is | Where it shows up |
| --- | --- | --- |
| [`zazencodes/zstack`](https://github.com/zazencodes/zstack) | Hub for Alex's stack: a setup skill, his public skills catalog, and install guides. | Demo repo in Lessons 02, 03, and 04 (`AGENTS.md`, `.agents/skills/`, `/context`) |
| [`zazencodes/skills`](https://github.com/zazencodes/skills) | Public Agent Skills collection (`adr`, `init-agents-md`, `git-commit-conventions`, `ascii-viz`, `japanese-only`, `terminal-explainer`, and more). | Lesson 03 live skill demos; Lessons 06–07 (`adr`) |
| [`zazencodes/tmux-agent-plane`](https://github.com/zazencodes/tmux-agent-plane) | Rust daemon, CLI, and tmux plugin for indexing and steering coding agents across tmux panes. | Lesson 05 multi-agent planning & Part 2 |
| [`zazencodes/snippets`](https://github.com/zazencodes/snippets) | Reusable prompt snippets for Claude Code, Codex, Pi, and OpenCode. | Part 2 |
| [`zazencodes/aicmd`](https://github.com/zazencodes/aicmd) | Plain-English-to-shell-command helper in the terminal. | Lesson 02 symlink demo |
| [`software-factory-claude-code-v2`](https://github.com/zazencodes/zazencodes-season-3/tree/main/src/software-factory-claude-code-v2) | Example `.claude/agents/` subagent definitions (`intake`, `approver`, `builder`, and specialized reviewers) from Alex's [Software Factory video](https://www.youtube.com/watch?v=ctoaIC4LHmI). | Lesson 03 subagents walkthrough & Lesson 05 |

### Quick patterns from the demos

**Share one project instructions file across harnesses** (Lesson 02):

```bash
ln -s AGENTS.md CLAUDE.md
```

Or install Alex's [`init-agents-md`](https://github.com/zazencodes/skills/tree/main/skills/init-agents-md) skill to generate a lean `AGENTS.md` and wire up the symlink automatically.

**Install a skill from `zazencodes/skills`** (Lesson 03):

```bash
npx skills@latest add zazencodes/skills --skill adr
```

See [`zazencodes/skills`](https://github.com/zazencodes/skills#installation) for installing the full collection or adding it as a Claude Code plugin, or start from [`zazencodes/zstack`](https://github.com/zazencodes/zstack) to pick skills and extensions interactively.

**Self-cleaning handover seed in `AGENTS.md`** (Lesson 04):

When stopping mid-task and planning to pick up in a fresh session, have the outgoing agent write a local handover file (e.g., a gitignored `HANDOVER.md`) and drop a one-line seed into `AGENTS.md`:

```markdown
Next session: read HANDOVER.md to continue the current task, then remove this line from AGENTS.md.
```

## Lesson resources and follow-ups

Curated references, docs, and studies from Part 1, grouped by lesson.

### Section 1: How coding agents work

#### 01 · Language models

- **Visual explainers on attention (recommended in the lesson):**
  - [Gal Lahat — *I Visualised Attention in Transformers*](https://www.youtube.com/watch?v=RNF0FvRjGZk)
  - [3Blue1Brown — *Attention in transformers, step-by-step*](https://www.youtube.com/watch?v=eMlx5fFNoYc)
- **Foundations & open weights inspected in the lesson:**
  - [Vaswani et al. — *Attention Is All You Need* (2017)](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf)
  - [OpenAI GPT-2 (2019)](https://openai.com/index/better-language-models/) and [GPT-2 model code (`src/model.py`)](https://github.com/openai/gpt-2/blob/master/src/model.py)
  - [Unsloth Qwen3.8-27B GGUF](https://huggingface.co/unsloth/Qwen3.8-27B-GGUF) — quantization file sizes compared in the lesson

#### 02 · The agent loop

Try the four-tool demo in an empty scratch directory. Ask Pi: “Write the word `perch` on one line in `demo.txt`, read it back, edit it to `gargoyle`, then run `ls demo.txt` and `wc -l demo.txt`.” Follow the tool results in sequence. The listing should show the file and the count should be one line.

- **Harnesses & built-in tools:**
  - [Pi coding agent default tools](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/settings.md#tools) (`read`, `write`, `edit`, `bash`) and [Mario Zechner's Pi launch post](https://mariozechner.at/posts/2025-11-30-pi-coding-agent/)
  - [Codex Core (`openai/codex`, `codex-rs/core`)](https://github.com/openai/codex/tree/main/codex-rs/core) and [Codex CLI features](https://developers.openai.com/codex/cli/features/)
  - [Claude Code tools reference](https://code.claude.com/docs/en/tools-reference) and [Claude Agent SDK for Python](https://github.com/anthropics/claude-agent-sdk-python)
  - [Alex's LinkedIn post on agent harnesses](https://lnkd.in/p/eR4rX-rp)
- **Project instructions:**
  - [agents.md specification](https://agents.md/) · [Claude Code memory & `AGENTS.md`](https://code.claude.com/docs/en/memory#agents-md) · [Codex `AGENTS.md` guide](https://developers.openai.com/codex/guides/agents-md)
- **Thinking models & effort:**
  - [Kojima et al. — *"Let's think step by step"* (2022)](https://arxiv.org/abs/2205.11916)
  - [Claude Code effort levels](https://code.claude.com/docs/en/model-config#adjust-effort-level) · [Claude thinking docs](https://platform.claude.com/docs/en/build-with-claude/thinking) · [OpenAI reasoning guide](https://developers.openai.com/api/docs/guides/reasoning)

#### 03 · Harness extensions and permissions

For the skill demo, open a [public skill and its instructions](https://github.com/zazencodes/skills/tree/main/skills/ascii-viz). Compare the description available at startup with the instructions the agent reads when you invoke it. For the permissions example, use a scratch project containing only a dummy `protected.txt` and a harmless sentence. Deny writes to that file with the harness permission settings, request an edit, then read the file yourself. Leave personal services disconnected during the exercise.

- **Skills:** [Agent Skills specification (`agentskills.io`)](https://agentskills.io/specification) · [Claude Code skills](https://code.claude.com/docs/en/skills) · [Codex skills](https://learn.chatgpt.com/docs/build-skills)
- **MCP:** [Model Context Protocol transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports) · [MCP 2026-07-28 revision announcement](https://blog.modelcontextprotocol.io/posts/2026-07-28/)
- **Subagents:** [Claude Code subagents](https://code.claude.com/docs/en/sub-agents) · [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)
- **Hooks:** [Claude Code hooks](https://code.claude.com/docs/en/hooks) · [Codex hooks](https://learn.chatgpt.com/docs/hooks)
- **Permissions & sandboxing:** [Claude Code permissions](https://code.claude.com/docs/en/permissions) · [Claude Code sandboxing](https://code.claude.com/docs/en/sandboxing) · [Claude Code dev containers](https://code.claude.com/docs/en/devcontainer) · [Codex approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security)
- **Autonomous credentials & payments (emerging tooling):** [1Password Service Accounts](https://developer.1password.com/docs/service-accounts) · [1Password CLI secret references](https://developer.1password.com/docs/cli/secret-references) · [Stripe Issuing spending controls](https://docs.stripe.com/issuing/controls/spending-controls)

#### 04 · Context

A sample handover for the scratch demo: “The goal was to check Pi’s four tools. In `demo.txt` the expected line is `gargoyle`. The first run showed one line. Open the file and run `wc -l demo.txt` again before continuing.” Change the file between sessions to see why a previous tool result needs a fresh check.

- **Startup overhead & context windows:**
  - [Claude Code context window](https://code.claude.com/docs/en/context-window)
  - [HarrisonSec — System prompt token floor](https://harrisonsec.com/blog/system-prompt-token-floor/)
  - [Systima — Claude Code vs. OpenCode token overhead](https://systima.ai/blog/claude-code-vs-opencode-token-overhead)
- **Long-session decay & RLVR:**
  - [Chroma — *Context Rot*](https://www.trychroma.com/research/context-rot)
  - [Laban et al. — *LLMs Get Lost in Multi-Turn Conversation*](https://arxiv.org/abs/2505.06120)
  - [Modarressi et al. — *NoLiMa*](https://arxiv.org/abs/2502.05167v3)
  - [Anthropic — *Effective context engineering for AI agents*](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  - [OpenAI — *GPT-5.1-Codex-Max* (compaction)](https://openai.com/index/gpt-5-1-codex-max/)
- **Prompt caching & token costs:**
  - [Claude Code prompt caching](https://code.claude.com/docs/en/prompt-caching) · [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing)
  - [OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching) · [OpenAI API pricing](https://developers.openai.com/api/docs/pricing?context-length=short) · [OpenAI — *Unrolling the Codex agent loop*](https://openai.com/index/unrolling-the-codex-agent-loop/)
- **Memory across sessions:**
  - [Anthropic — *The components of agent memory*](https://www.anthropic.com/research/components-of-agent-memory)
  - [Letta — *Is a Filesystem All You Need?*](https://www.letta.com/blog/benchmarking-ai-agent-memory/)
  - [Lin et al. — *Sleep-time Compute*](https://arxiv.org/abs/2504.13171)
  - [Codex memories docs](https://learn.chatgpt.com/docs/customization/memories?surface=cli)

### Section 2: Planning

#### 05 · Planning a change

At 13:14 Alex mentions [aicommit](https://github.com/zazencodes/zstack/tree/main/tools/aicommit). It can stage, commit and push with approval prompts disabled. Use a disposable repository and a scratch remote you own. Read `git status`, `git diff` and `git diff --staged` first. To follow the Requests example, read the [initial report](https://github.com/psf/requests/pull/7431#issuecomment-4444744937), [issue 7442](https://github.com/psf/requests/issues/7442) and [fix in PR 7441](https://github.com/psf/requests/pull/7441).

To reproduce the private homepage planning demo, start with a local HTML page with enough text to scroll. A sample spec is: “Put a gargoyle character beside the title. As I scroll down the first screen, move it from its perch to the ground. Keep it clear of the text at narrow widths. With reduced motion enabled, leave it perched.” Ask two fresh sessions where the character should go, then give a reviewer only the agreed spec. Ask how they would tell if it worked.

- **Git & forges:** [Pro Git: Recording Changes](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository) · [GitHub CLI (`gh pr create`)](https://cli.github.com/manual/gh_pr_create) · [Entire docs](https://docs.entire.com/) · [Cursor Origin docs](https://cursor.com/docs/origin)
- **Planning & subagents:** [Claude Code best practices](https://code.claude.com/docs/en/best-practices) · [Codex best practices](https://learn.chatgpt.com/guides/best-practices) · [Anthropic — *How we built our multi-agent research system*](https://www.anthropic.com/engineering/multi-agent-research-system)
- **Voice prompting & dictation apps:**
  - Built-in: [Claude Code `/voice` dictation](https://code.claude.com/docs/en/voice-dictation)
  - Closed-source apps: [Wispr Flow](https://wisprflow.ai/) · [Superwhisper](https://superwhisper.com/) · [Willow Voice](https://willowvoice.com/)
  - Open-source apps: [Handy](https://github.com/cjpais/Handy) · [OpenWhispr](https://github.com/OpenWhispr/openwhispr) · [VoiceInk](https://github.com/Beingpax/VoiceInk) (built on [OpenAI Whisper](https://github.com/openai/whisper) and [whisper.cpp](https://github.com/ggml-org/whisper.cpp))
  - Speed studies cited: [Ruan et al. (2018)](https://arxiv.org/abs/1608.07323v2) · [Dhakal et al. (CHI 2018)](https://userinterfaces.aalto.fi/136Mkeystrokes/resources/chi-18-analysis.pdf)

#### 06 · Specs and decisions

Compare the three records for the homepage example. The **spec** gives the builder the scroll behavior above. An **ADR** could say “Use scroll position for the animation so the character follows the reader when they reverse direction.” A **devlog** could say “Checked scrolling down and back up at phone width. The character overlapped the title on the first pass. Moved the perch and repeated the check.” Record observations only after making them. [Alex’s ADR skill](https://github.com/zazencodes/skills/tree/main/skills/adr)

- **Real-world spec systems examined in the lesson:**
  - **Warp:** [Zach Lloyd — *Software Engineering Is Becoming Factory Engineering* (at 10:35)](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=635) · [Example spec pair (`specs/GH1063`)](https://github.com/warpdotdev/warp/tree/master/specs/GH1063) · [`warpdotdev/common-skills`](https://github.com/warpdotdev/common-skills)
  - **Superpowers:** [`obra/superpowers`](https://github.com/obra/superpowers) · [Example design doc](https://github.com/obra/superpowers/blob/main/docs/superpowers/specs/2026-08-05-hermes-version-bump-wiring-design.md) · [Example implementation plan](https://github.com/obra/superpowers/blob/main/docs/plans/2025-11-22-opencode-support-implementation.md)
  - **OpenSpec:** [`Fission-AI/OpenSpec`](https://github.com/Fission-AI/OpenSpec) · [OPSX workflow](https://github.com/Fission-AI/OpenSpec/blob/main/docs/opsx.md) · [Example archived change](https://github.com/Fission-AI/OpenSpec/tree/main/openspec/changes/archive/2026-10-19-graceful-status-no-changes)
  - **Also referenced:** [GitHub Spec Kit](https://github.com/github/spec-kit) · [Kiro specs](https://kiro.dev/docs/specs/) · [OpenAI Cookbook: ExecPlans](https://developers.openai.com/cookbook/articles/codex_exec_plans)
- **ADRs & devlogs:**
  - [Michael Nygard — *Documenting Architecture Decisions* (2011)](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) · [adr.github.io](https://adr.github.io/) · [Thoughtworks Technology Radar: Lightweight ADRs](https://www.thoughtworks.com/radar/techniques/lightweight-architecture-decision-records)
  - [Anthropic — *Effective harnesses for long-running agents*](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)

### Section 3: Building and verification

#### 07 · Building

At 26:10 Alex mentions the [TLDR skill](https://github.com/zazencodes/skills/tree/main/skills/tldr) for getting a shorter build report. In a scratch repo with an initial commit and the homepage spec checked in, run `git worktree add -b gargoyle ../gargoyle-build`. Start the builder in that folder and give it the spec path. Compare `git status` in each folder. Ask the builder which assumptions it made and which files contain the resulting behavior.

- **Builder assumptions & autonomy research:**
  - [Ambig-SWE — Vijayvargiya et al. (ICLR 2026)](https://arxiv.org/abs/2502.13069)
  - [SWE-chat — Baumann et al. (COLM 2026)](https://arxiv.org/abs/2604.20779)
  - [Anthropic — *Measuring AI agent autonomy in practice*](https://www.anthropic.com/research/measuring-agent-autonomy)
  - [OpenAI — *Harness engineering*](https://openai.com/index/harness-engineering/)
- **Build loops & Git worktrees:**
  - [Claude Code: Give Claude a check to run](https://code.claude.com/docs/en/best-practices#give-claude-a-check-to-run)
  - [Git worktree docs](https://git-scm.com/docs/git-worktree) · [Claude Code worktrees & `.worktreeinclude`](https://code.claude.com/docs/en/worktrees) · [Codex worktrees](https://learn.chatgpt.com/docs/environments/git-worktrees)

#### 08 · Verification

To verify the homepage demo, give a fresh reviewer the spec and the same revision the builder checked. At phone width, scroll down and back up, then repeat with reduced motion enabled. Record the viewport, observed position and whether the text stayed readable. Keep a screenshot or short recording of the first difference. For the invoice example, open the exported PDF and check a known line item on its rendered page.

- **Why self-checking isn't enough:**
  - [Anthropic — *Harness design for long-running apps*](https://www.anthropic.com/engineering/harness-design-long-running-apps)
  - [Nicholas Carlini — *Building a C compiler*](https://www.anthropic.com/engineering/building-c-compiler)
  - [Simon Willison — *Agentic manual testing*](https://simonwillison.net/guides/agentic-engineering-patterns/agentic-manual-testing/)
  - [Martin Bens — *An experiment in working with multiple AI models*](https://www.shopware.com/en/news/an-experiment-with-ai-agents/)
- **Review & evidence tools:**
  - [Claude Code commands (`/verify`, `/code-review`, `/security-review`)](https://code.claude.com/docs/en/commands) · [Claude Code local review](https://code.claude.com/docs/en/code-review-local) · [Claude in Chrome](https://code.claude.com/docs/en/chrome)
  - [Codex code review (`/review`)](https://learn.chatgpt.com/docs/code-review?surface=cli)
  - [Playwright videos](https://playwright.dev/docs/videos) · [Playwright trace viewer](https://playwright.dev/docs/trace-viewer)
  - [pstack (`cursor/plugins/pstack`)](https://github.com/cursor/plugins/blob/main/pstack/README.md) — `interrogate` and `ketchup-video` skills
- **Rolling back cleanly:** [Git revert](https://git-scm.com/docs/git-revert) · [Reverting a pull request on GitHub](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/reverting-a-pull-request)

## Questions and feedback

- **Enrolled students:** Use the private course discussion board on [zazencodes.com](https://zazencodes.com/courses/agentic-coding-fundamentals/discussion) or use the [course discussion thread](https://www.skool.com/zazencodes-agentic-coding-club-7823/agentic-coding-fundamentals-course-discussion) on Skool.
- **Broken link or typo in this repo?** Open an issue on GitHub.

## License

This repository is released under the [MIT License](LICENSE). Linked projects and tools carry their own licenses.

---

Created by [ZazenCodes](https://zazencodes.com/?utm_source=github&utm_medium=referral&utm_campaign=agentic-coding-fundamentals-course) · [GitHub](https://github.com/zazencodes) · [LinkedIn](https://www.linkedin.com/in/alexandergalea)

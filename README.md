<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Launch Video Producer Agent: Give it your product and get a launch video planned second by second. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Launch Video Producer: the full plan for your launch video, shot by shot

Launch video planner: an AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>Give it your product and get a launch video planned second by second.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 2.3.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/launch-video-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the example in the repo: the brief for a fictional note app, then the format it picked and the first beats of the film." width="100%"></picture></p>

</div>

**Launch Video Producer Agent** is a free, open-source AI agent skill that plans a product launch video from
brief to final QA. It picks a format from a catalogue of 46 video constructions, writes a second-by-second beat sheet
and a shot list, then maps production to the tools already on hand. It is for founders, marketers and developers
launching a SaaS, an app, an AI tool, a device or a service.

It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

Part of Bhawesh Tibrewal's AI Crew. See the whole crew at https://github.com/bhaweshtibrewal/ai-agents

## What it does

<h3>A beat sheet, second by second</h3>

<img align="right" src="assets/row-1.svg" alt="A beat sheet, second by second: quoted from the worked example" width="470">

Every beat has a time, a job, a picture and the words on screen.

<br clear="all">

<h3>It checks its own plan</h3>

<img align="right" src="assets/row-2.svg" alt="It checks its own plan: quoted from the worked example" width="470">

The QA pass lists the failures first, each with a fix.

<br clear="all">

<h3>One film, five posts</h3>

<img align="right" src="assets/row-3.svg" alt="One film, five posts: quoted from the worked example" width="470">

New first seconds and overlay lines let you post the same film again.

<br clear="all">

**What it won't do:** everyday social posts (use the [Social Content Creator Agent](https://github.com/bhaweshtibrewal/social-content-creator-agent)) or launch timing (use the [Launch Planner Agent](https://github.com/bhaweshtibrewal/launch-planner-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

Give it your product. It walks you through seven steps and writes every output to files in your project:

1. **Intake brief.** Product, audience, the one outcome, proof, assets, length, platform, tools.
2. **Format pick.** Three candidates from a catalogue of 46 video constructions, and one recommendation.
3. **Beat sheet.** Second by second: visual, on-screen text, voiceover, sound effects, music.
4. **Shot list and asset list.** With missing assets and unclear rights flagged.
5. **Production plan.** Steps for the tools you actually have: Remotion or HyperFrames code, After Effects,
   Premiere, CapCut, Screen Studio, AI video models or just a phone and a laptop.
6. **QA pass.** A checklist for hook, readability, pacing, sound, truth, rights, brand and export.
7. **Five repost variants.** New first seconds and overlay lines, so one strong film can be posted five times.

It also covers a generated-footage reel with a voiceover (Path G in `references/production-pipelines.md`): one place
per scene, one reference still per place, the footage cut to the voice and a speaking budget of about 2.4 to 2.5
words a second checked in the beat sheet and the QA list. Social cuts go to Social Content Creator Agent, launch
timing to Launch Planner Agent and brand assets to Brand Designer Agent.

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/launch-video-agent
```

It works as a Claude Code skill and subagent, and as plain instructions for other coding agents (see `AGENTS.md`).
The Claude Code plugin route, the manual copy and the `AGENTS.md` route are under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add launch-video -- npx -y bhaweshtibrewal-crew --only launch-video-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, a demo and how it works</b></summary>

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/launch-video-agent.md`, or detects what it can from your project and asks at most 5 short questions with suggested
defaults. It reads what your product does today, your brand files and the tools at hand, then asks which platforms come first. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## Demo: a real beat sheet

The repo ships one complete run for a fictional product in `examples/acme-notes/`: brief, format shortlist, beat
sheet, shot list, production plan, QA report and repost variants. These are the first four beats of its 20-second
launch video, copied from `examples/acme-notes/beat-sheet.md` (the voiceover, sound effects and music columns are
left out here):

| # | Time (s) | Purpose | Visual | On-screen text |
|---|---|---|---|---|
| 1 | 0.0-1.5 | hook | Phone screen full frame: a long list of voice memos, the newest ones pulse | "14 voice memos." then "Not one replayed." |
| 2 | 1.5-3.5 | problem | Push in on one memo's waveform until it fills the frame | "The plan is in there somewhere." word by word |
| 3 | 3.5-5.5 | reveal | Waveform collapses to a dot, dot pops into the logo (scale 0 to 1.08 to 1) | "Acme Notes" |
| 4 | 5.5-8.5 | feature | Left half: waveform plays. Big type slams in | "Memo in." sub "Talk for three minutes." |

The same beats exist as data in `beat-sheet.json`. The `remotion-starter/` project renders that JSON as a rough cut
of kinetic type, so timing and words can be checked before real scenes are built.

## How it works

The agent follows the workflow in `skills/launch-video-agent/SKILL.md` and loads one of 16 reference files only when
a step needs it (formats, hooks, pacing, motion, sound, typography, legal and more). Every output is written to
files in the project, so each step can be reviewed and changed.

### The launch video study behind it

A study of 354 short launch and tech videos, each broken down by hook, beat structure, transitions, framing,
motion, type, colour, sound, pacing and ending (349 counted after dropping 5 low-confidence notes). Audience
numbers were ignored on purpose: the skill teaches how videos are built, not which ones went viral. See
`skills/launch-video-agent/references/evidence.md`.

No clips, frames or captions from the studied videos are included. All guidance is written in generic craft
language.

Numbers from that study, all in `references/evidence.md`:

| Measure | Value |
|---|---|
| Median length | 24.1 s (mean 27.1, range 5 to 146) |
| Median scene changes per 10 s | 4 |
| Median words on screen per beat | 3 |
| Videos that loop back to the first frame | 25% |

</details>

<details>
<summary><b>Example prompts</b></summary>

## Example prompts

```text
Make a launch video plan for our app. It turns meeting recordings into task lists.
Audience: small agency owners. We have screen recordings, our logo and a phone. 20 seconds, vertical.
```

```text
Use the launch-video-director agent. We are launching a desk lamp with a wireless charger in the base.
We have product photos and After Effects. Give me three formats and write the beat sheet for the best one.
```

```text
Here is our beat sheet. Run the QA checklist and give me five repost variants.
```

</details>

<details>
<summary><b>How it compares and what it does not do</b></summary>

## Launch Video Producer Agent compared with planning a launch video by hand

| Job | By hand | With Launch Video Producer Agent |
|---|---|---|
| Choosing a format | Collect references and guess which construction fits the product | Three candidates from a catalogue of 46 video constructions and one recommendation |
| Timing | A loose script with no seconds on it | A second-by-second beat sheet: visual, on-screen text, voiceover, sound effects and music for every beat |
| Assets and rights | Gaps appear halfway through the edit | A shot list and an asset list, with missing assets and unclear rights flagged first |
| Production steps | General tutorials for one tool | A plan written for the tools already on hand |
| Quality check | A last look before posting | A checklist for hook, readability, pacing, sound, truth, rights, brand and export |
| Reposting | The same file posted again | Five variants with new first seconds and overlay lines |

## What Launch Video Producer Agent does not do

- It does not render a finished film on its own. It plans the film and writes the production steps. The
  `remotion-starter/` project gives a rough cut of kinetic type from a beat-sheet JSON.
- It does not predict reach. Audience numbers were left out of the study on purpose.
- It does not include clips, frames or captions from the studied videos.
- It does not invent product claims. Proof comes from the intake brief.

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Launch Video Producer Agent is one folder in the open Agent Skills format (`skills/launch-video-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install launch-video-agent@bhaweshtibrewal` or copy `skills/launch-video-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/launch-video-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/launch-video-agent
mkdir -p ~/.agents/skills && cp -R launch-video-agent/skills/launch-video-agent ~/.agents/skills/
```

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Launch Video Producer Agent?

Launch Video Producer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It
plans a launch video for any product in seven steps: intake brief, format pick, beat sheet, shot list and asset
list, production plan, QA pass and five repost variants. It runs inside a coding agent such as Claude Code and
writes every output to files.

### Is Launch Video Producer Agent a Claude skill?

Yes. Launch Video Producer Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Launch Video Producer Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Launch Video Producer Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/launch-video-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Launch Video Producer Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How do I plan a product launch video with AI?

Install the skill, then describe the product, the audience, the assets on hand, the length and the platform in one
prompt. The agent asks for anything missing, proposes three formats with one recommendation and writes the beat
sheet, the shot list and the production plan as files. The example prompts below are a working start.

### What is a beat sheet for a launch video?

A beat sheet is a second-by-second plan of a video. For every beat it lists the time range, the purpose (for example hook,
problem, reveal, feature, proof or call to action), the visual, the on-screen text, the voiceover, the sound effects
and the music. A filled one is in `examples/acme-notes/beat-sheet.md`.

### How long should a product launch video be?

In the study behind this skill the median launch video ran 24.1 seconds (mean 27.1, range 5 to 146). The right
length depends on the platform and the product, so the skill asks for both in the intake brief and times every beat
to fit.

### Does Launch Video Producer Agent render the video?

No. It plans the video and writes production steps for the tools a team already has. For code-based video the
`remotion-starter/` project turns a beat-sheet JSON into a rough cut (`npm run render` writes
`out/launch-film.mp4`), which is then replaced scene by scene with real components.

### Which video tools does it work with?

The production plan is written for the tools named in the brief: Remotion or HyperFrames code, After Effects,
Premiere, CapCut, Screen Studio, AI video models or just a phone and a laptop.

### Does it work with Codex, Cursor or other coding agents?

The repo ships `AGENTS.md`, which describes the same workflow as plain instructions and points at the same files.
Any coding agent that reads `AGENTS.md`, or accepts pasted instructions, can follow it. The skill and the
`launch-video-director` subagent are packaged for Claude Code.

### Is Launch Video Producer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

The skill lives in `skills/launch-video-agent/` (`SKILL.md`, `references/`, `templates/`). The subagent is in
`agents/`. Pick one route. The plugin manifest relies on the default `skills/` and `agents/` folders. Installer
commands change between versions, so check them against your tool's docs if one fails.

### 1. Claude Code plugin marketplace

This repo is its own marketplace (`.claude-plugin/marketplace.json`). In Claude Code:

```text
/plugin marketplace add bhaweshtibrewal/launch-video-agent
/plugin install launch-video-agent@launch-video-agent
```

A local clone works too: `/plugin marketplace add ./launch-video-agent`. The plugin brings the skill and the
`launch-video-director` subagent.

### 2. Manual copy into your skills folder

```bash
git clone https://github.com/bhaweshtibrewal/launch-video-agent launch-video-agent
cp -R launch-video-agent/skills/launch-video-agent ~/.claude/skills/
cp launch-video-agent/agents/launch-video-director.md ~/.claude/agents/   # optional subagent
```

For one project only, copy into `<project>/.claude/skills/` and `<project>/.claude/agents/` instead.

### 3. `npx skills add`

The open skills installer looks for `SKILL.md` files in a repo (here `skills/launch-video-agent/SKILL.md`):

```bash
npx skills add bhaweshtibrewal/launch-video-agent
```

### 4. Codex, Cursor and other agents

Point the agent at `AGENTS.md`, or copy its contents into your project's agent instructions (`AGENTS.md` for
Codex, a rule file for Cursor). It describes the same workflow and points at the files in
`skills/launch-video-agent/`.

</details>

<details>
<summary><b>Repo layout, rebuilding the catalogue, checks and changelog</b></summary>

## Repo layout

```text
skills/launch-video-agent/SKILL.md         the workflow (Claude Code skill)
skills/launch-video-agent/references/      craft detail (formats, hooks, motion, sound, legal and more)
skills/launch-video-agent/templates/       brief, beat sheet, shot list
agents/launch-video-director.md            Claude Code subagent
AGENTS.md                                  the same workflow for other agents
examples/acme-notes/                       one complete filled run for a fictional product
remotion-starter/                          minimal Remotion project that renders a beat-sheet JSON
tools/aggregate_notes.py                   rebuilds the evidence counts from per-video notes
tools/check_repo.py                        lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json                 plugin manifest
.claude-plugin/marketplace.json            single-plugin marketplace
assets/                                    README banners and the social preview image (SVG sources, PNG renders)
llms.txt                                   a short map of this repo for coding agents
CITATION.cff                               how to cite this repo
.github/repo-meta.json                     GitHub description, homepage and topics
```

## Rebuilding the catalogue

`tools/aggregate_notes.py` turns a folder of per-video craft notes into counts (archetypes, hook types,
transitions, techniques, sound types, durations, pacing, endings). It uses only the Python standard library.

```bash
python3 tools/aggregate_notes.py path/to/notes/ --out report.md --json counts.json
python3 tools/aggregate_notes.py path/to/notes/ --include-low   # count low-confidence notes at half weight
```

Free-text values are mapped to fixed family lists (archetype, transition, tool, ending). The report gives each
value's primary family (first match, shares add to 100%), the multi-label families, the unmatched share and a
count per format in `formats.md`. Low-confidence notes are excluded unless you pass `--include-low`.

**What the script does not see:** it counts words, so a family can be wrong when a note uses a word in another sense. It cannot tell if a note
describes the video well. It names lines and fields it left out, but the exit code is 0 as long as one note was counted.

Each note is one JSON object per line (`.jsonl`). Fields:

| Field | Type | Meaning |
|---|---|---|
| `id` | string | Your own id for the video. Never printed in the report. |
| `duration_s` | number | Length in seconds |
| `aspect` | string | `9:16`, `16:9 letterboxed in 9:16`, `1:1` or `other` |
| `archetype` | string | Short name of the format |
| `hook_0_2s` | object | `visual`, `text_on_screen`, `audio`, `hook_type` |
| `structure` | list | Beats: `t`, `beat`, `purpose` (hook, problem, reveal, feature, proof, payoff, cta, loop) |
| `transitions` | list | Named moves with timing |
| `camera_framing` | list | How it is shot or framed |
| `motion_design` | list | How things move |
| `typography` | object | `font_feel`, `placement`, `size`, `animation`, `words_per_beat` |
| `colour_light` | string | Palette, background, accent, grade, glow |
| `sound` | object | `type`, `voiceover_style`, `sfx_used`, `music_feel`, `sync` |
| `pacing` | object | `scene_changes_per_10s`, `hard_cuts`, `rhythm` |
| `ending_cta` | string | How it ends |
| `loop` | string | Whether the last frame leads back into the first |
| `techniques` | list | `NAME: what it is and why it works` |
| `tools_guess` | list | Tools that likely made it |
| `recipe` | string | How to rebuild the construction for a product launch |
| `watch_outs` | string | What breaks it if copied badly |
| `confidence` | string | `high`, `medium` or `low` |

Write notes in generic craft language. Do not copy captions or name the people who made the videos.

## Checking the repo

`tools/check_repo.py` fails (exit 1) on source names, post ids, audience counts, em dashes, Oxford commas, local
paths, emails, phone numbers and any line copied from the study notes' hooks, captions and quoted lines. When notes
are given (`--notes` or `LVA_NOTES`), a missing path, an empty file or notes that give no caption strings also
fail the run, so a typo can never pass the check by accident. Run it before every commit:

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --notes path/to/notes/   # or set LVA_NOTES; without notes the caption check is skipped
gitleaks detect --source .
```

## Changelog

### v2.0.0

- Evidence rebuilt from all 354 notes (349 counted). Low-confidence notes are excluded by default and the method
  is written down in `evidence.md`. Every number in `evidence.md`, `pacing.md`, `hooks.md`, `sound-design.md`,
  `camera-and-framing.md`, `endings-and-loops.md`, `production-pipelines.md` and `structures.md` is updated.
- `aggregate_notes.py`: fixed family lists for archetypes, transitions, tools and endings, with primary and
  multi-label counts. Unmatched transitions fell from 23% to 4.1% of uses; unmatched archetypes are 0.3%.
  Per-format counts and an `--include-low` switch.
- `formats.md`: 11 new formats (36 to 46): screen as portal, time-box story, screenshot slot machine, document as
  frame, boss-fight health bar, live self-edit demo, double reveal, cheap home stunt vs cinematic, product as
  narrator, familiar app UI as the story device, colour brings it to life. New variants on formats 1, 9, 24
  and 31. Every format now states how many notes it was seen in.
- New `tools/check_repo.py` lint.
- New `examples/acme-notes/`: a complete filled run for a fictional product.
- New `remotion-starter/`: a beat-sheet JSON rendered with the motion defaults.
- Plugin layout: the skill moved to `skills/launch-video-agent/`, a marketplace manifest was added and the install
  steps cover the marketplace, a manual copy, `npx skills add` and `AGENTS.md`.

### v1.0.0

- First release: skill, 35-format catalogue, references, templates, director subagent and notes aggregator, built
  from 348 notes.

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/launch-video-agent/issues/new?template=agent-got-it-wrong.yml&agent=Launch%20Video%20Producer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/launch-video-agent/edit/main/skills/launch-video-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Launch Video Producer Agent, Copyright 2026 Bhawesh Tibrewal.

Part of Bhawesh Tibrewal's AI Crew. See the whole crew at https://github.com/bhaweshtibrewal/ai-agents

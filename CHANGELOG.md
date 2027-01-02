# Changelog

## 2.3.3

Script fixes only, all in `tools/aggregate_notes.py`. Each has a test that failed before and passes now.

- Fixed: an ending noted as "no logo" was counted as a logo. It now counts as no end card.
- Fixed: a sound type that names two kinds ("music + sfx") was counted as music. It now counts as a mix.
- Fixed: "slow build" written with a space was not read as slow-build.
- Fixed: a loop note that starts "loop note: yes" was counted as no loop, because "note" holds "not".
- Fixed: `transition_uses` said 1 when no transition was noted. It now says 0.
- Fixed: two notes without an id that start with the same long text counted once. Both count now.
- Fixed: `--out` could write over a notes file found inside an input folder. It now stops.

## 2.3.2

- The page has a new title: "Launch Video Producer: the full plan for your launch video, shot by shot". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## 2.3.1

Fixes to `tools/aggregate_notes.py`. The skill itself is unchanged.

- Fixed: a line in the notes that is a list instead of an object crashed the count. It is left out and named with its file and line.
- Fixed: a field of the wrong type crashed the count or was counted letter by letter. The field is left out and named.
- Fixed: a path that does not exist was skipped without a word when another path had notes. That is now exit 2.
- Fixed: a set with only low-confidence notes gave a report full of zeros. That is now exit 2. No notes at all is exit 2 too (it was 1).
- Fixed: the first note was lost in a file with a byte order mark.
- `--out` and `--json` refuse to replace one of the input files.

## 2.3.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## 2.2.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## 2.1.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## 2.1.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `launch-video-agent@bhaweshtibrewal`.

## Earlier releases

See the Changelog section of the [README](README.md#changelog).

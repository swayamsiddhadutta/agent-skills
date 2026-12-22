# Agent skills

My personal skills for coding agents, shaped by my own sessions and mistakes. Each one is a folder with a `SKILL.md`, and the same copy works in Claude Code and Codex.

| Skill | What it does | Say |
|---|---|---|
| [`session-retro`](skills/session-retro/SKILL.md) | Five-minute wrap-up: what I learned, whether it is a reusable pattern, and a fix for each agent mistake | "let's wrap up" |
| [`vet-skill`](skills/vet-skill/SKILL.md) | Reviews someone else's skill before installing it, with a [scanner](skills/vet-skill/scripts/scan.py) for risky lines | "is this skill safe to install?" |

## Install

```bash
git clone https://github.com/swayamsiddhadutta/agent-skills.git
cd agent-skills
./install.sh
```

`install.sh` links each skill into `~/.claude/skills` and `~/.codex/skills`. It never replaces a real folder or someone else's link. Because they are links, an edit here takes effect in both tools, and `git pull` updates them. It also turns on the pre-commit check below for this repo.

## Rules for this repo

- **Only my own skills live here.** Skills by other people are listed below with a link and the reviewed version, not copied. I fork one only when I change it.
- **Few and sharp.** A skill that never gets used is deleted.
- **Nothing private.** Skills describe a pattern, not where I learned it: no employer or client names, private paths, internal links or keys. The pre-commit check blocks keys, home folder paths and any word listed in `.private-words`, a file that stays on my machine.

## Skills I use from others

None yet. Each one goes through `vet-skill` first.

| Skill | Why I use it | Version reviewed |
|---|---|---|

## License

MIT

---
name: session-retro
description: Five-minute retro at the end of a coding, learning or design session. Turns the session into what the user learned (in their own words), a reusable skill, and a rule for each thing the agent got wrong. Use when the user says "retro", "wrap up", "what did I learn today", "let's close this session", "turn this into a skill", or asks how to keep or reuse what a session taught them, even if they never say "retro". Not for summarising a document, writing a commit message or a team sprint retro.
---

# Session retro

Keep a session's value after it ends. The user should leave with something they can recall, and the agents they use should make fewer repeat mistakes. Take about five minutes: a long retro does not get repeated.

Look back over this conversation first, so that every point comes from something that happened. If there is nothing to look back on, ask what the session was about.

## 1. What did the user learn?

Ask the user to say it in their own words before you offer yours. Recalling it is what makes it stick, and it shows what they misunderstood.

- Ask one question: "What are the one to three things you'd tell a friend about this session?"
- Then compare it with what happened. Confirm what is right, correct what is not, and name at most one important thing they missed.
- Shrink each point to a label of two to four words plus one sentence. Example: "Correct the premise: if the question assumes something false, say so before answering."

If they want you to go first, draft the points and ask them to rephrase the one that matters most.

## 2. Is there a repeatable pattern?

A pattern earns a skill only if all three are true:

- It is likely to come up again, in another project too.
- It has steps or checks that an agent would not reliably follow unprompted.
- It can be written without the details of this project.

Look at the skills they already have first. Updating one is better than adding a near-duplicate. Suggest at most one new skill per session, and say plainly when there is none: a few sharp skills get used, and a pile of vague ones gets in the way. If an existing skill was ignored or got in the way, suggest fixing or deleting it.

File it under one area: RAG, agents, system design, full stack, code review, or a new one if none fits.

## 3. What did the agent get wrong?

List real mistakes from this session, yours included: wrong assumptions, misread requests, broken commands, claims that had to be corrected. Do not soften them or pad the list. For each one, pick the smallest thing that would prevent it:

| Mistake | Where the fix goes |
|---|---|
| Only matters in this project | The project's instructions file (`CLAUDE.md` or `AGENTS.md`) |
| Would happen in any project | The user's own instructions file |
| Happened while following a skill | That skill |
| Can be checked by a machine | A test, linter or pre-commit hook, which beats a written rule |

Write the rule as an action with its reason: "Ask which diagram when several were discussed, because guessing cost a round." One-off slips need no rule.

## Finish

Show this, then ask which parts to save:

```
**Learned**
- Label: one sentence
**Skill**: new, update or none, and why
**Rules**
- Rule, and the file it goes in
**Next time**: the one thing to start with
```

Save only what the user approves. Learnings go in their learning log: use the file they name, or suggest `~/Documents/learning-log.md` with a dated heading, newest first.

Skills are often shared or public, so before saving one, remove employer and client names, private paths, keys, internal links and copied work code. Describe the pattern, not where it was learned. If you cannot tell whether something belongs to an employer, leave it out and say so.

# Arabic Learning

This repository exists to create and store resources for learning Arabic.

In particular, it will contain skills for AI agents to produce learning content. Agents working in this repository should treat those skills as the primary way to generate materials such as lessons, drills, examples, and other study resources, and should keep new content consistent with the skills and resources stored here.

## Skills

Skills follow the [Agent Skills](https://agentskills.io/specification) format. Each skill is a directory whose required file is `SKILL.md`.

Skills live in `.agents/skills/`. When a task matches a skill description, read that skill's `SKILL.md` and follow it.

Current skills:

- `anki-text-import`: write plain-text files that Anki can import

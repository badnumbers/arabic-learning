# Arabic Learning

This repository exists to create and store resources for learning Arabic.

In particular, it will contain skills for AI agents to produce learning content. Agents working in this repository should treat those skills as the primary way to generate materials such as lessons, drills, examples, and other study resources, and should keep new content consistent with the skills and resources stored here.

## Skills

Skills follow the [Agent Skills](https://agentskills.io/specification) format. Each skill is a directory whose required file is `SKILL.md`.

Skills live in `.agents/skills/`. When a task matches a skill description, read that skill's `SKILL.md` and follow it.

When you use a skill, say so in your reply and name the skill. This is requested explicitly because agents do not always announce skill use by default.

Current skills:

- `anki-text-import`: write plain-text files that Anki can import for the `Arabic word - Arabic audio - English word` note type
- `anki-month-dates`: create an Anki import file of Arabic and English dates for every day of a given month and year
- `anki-noun-counts`: create an Anki import file of Arabic singular, dual, and plural noun phrases from English counted-noun lines

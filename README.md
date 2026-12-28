# arabic-learning

Repository containing resources for Arabic learning, for example skills for AI agents to generate learning content.

Skills use the [Agent Skills](https://agentskills.io/specification) format and live in [`.agents/skills/`](.agents/skills/).

## Anki note type

The main note type is `Arabic word - Arabic audio - English word`. It creates three cards: one with Arabic text on the front, one with Arabic audio on the front, and one with English text on the front.

Import files from this repository leave `Arabic audio` empty. Anki does not create a card whose front is empty, so the Arabic audio card appears only after that field has a value. Once a recording is added, the audio card is generated automatically.

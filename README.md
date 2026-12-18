# Tech Thumbnail Designer

![license](https://img.shields.io/badge/license-MIT-blue) ![version](https://img.shields.io/badge/version-1.0.0-green) ![type](https://img.shields.io/badge/agent-skill-purple)

An agent skill that designs high-CTR, edited-style YouTube thumbnails for tech, CS, AI and programming videos.
Give it a video title and it returns a concept, a layered composition spec, image-generation prompts, and an optional rendered draft.

| Data Story | Hero Icon |
|---|---|
| ![data](skills/tech-thumbnail-designer/assets/example_data.png) | ![hero](skills/tech-thumbnail-designer/assets/example_hero.png) |

## Features
- 7 proven archetypes: Hero Icon, Versus Split, Face + Object, Data Story, Collage Stack, Cinematic Poster, Minimal Self-Portrait
- Headline formulas, typography and palette systems
- Copy-paste prompts for image generators
- Python tools for draft layouts and glowing graphs

## Repository structure
```
skills/tech-thumbnail-designer/
├── SKILL.md
├── references/   (archetypes, text-rules, palettes, prompt-templates)
├── scripts/      (compose_thumbnail.py, make_graph.py)
├── assets/       (examples)
└── requirements.txt
```

## Installation
**Claude.ai / app:** zip the `tech-thumbnail-designer` folder (folder at zip root), then Settings > Capabilities > Skills > Upload.
**Claude Code:** `cp -r skills/tech-thumbnail-designer ~/.claude/skills/`
**Optional scripts:** `pip install -r skills/tech-thumbnail-designer/requirements.txt`

## Usage
> Make a thumbnail for my video "Why Nobody Switched to Windows on ARM".

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). Licensed under [MIT](LICENSE).

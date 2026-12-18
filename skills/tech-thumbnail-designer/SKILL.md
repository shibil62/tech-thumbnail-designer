---
name: tech-thumbnail-designer
description: Design high-CTR, edited-style YouTube thumbnails for tech, programming, computer science, AI, hardware and software videos. Produces a thumbnail concept, a layered composition spec, AI image-generation prompts for each asset, and optionally renders a draft with the bundled scripts. Use this skill whenever the user mentions thumbnails, video covers, YouTube channel branding, "make a thumbnail for my video", or gives a tech video title or topic and wants visuals for it, even if they do not say the word "thumbnail".
---

# Tech Thumbnail Designer

Turns a video topic into a professionally *edited* thumbnail (not a slapped-together template).
The style is distilled from top tech channels: one hero object, huge short text, one accent device, and strong contrast.

## Workflow

1. **Collect the brief** (ask only for what is missing; infer the rest):
   - Video title or one-line topic
   - The single claim or emotion of the video (e.g. "it's dead", "it's free", "it's faster than you think")
   - Any recognisable subject: logo, chip, app icon, code editor, phone, robot
   - Presenter face available? (yes/no). Never invent or imitate a real person's face.
2. **Pick the archetype** from `references/archetypes.md` (see table below).
3. **Write the text**: 1-4 words, max ~20 characters visible. It must *add* to the title, not repeat it. See `references/text-rules.md`.
4. **Choose a palette**: black or white base + at most 2 accent colours (one "hot" colour, e.g. red/orange/green, for the highlight). See `references/palettes.md`.
5. **Output the Thumbnail Spec** (format below).
6. **Generate assets** with the prompts in `references/prompt-templates.md`, or, if tools exist, render a draft with `scripts/compose_thumbnail.py` and `scripts/make_graph.py`.
7. **Run the QA checklist** and revise once.

## Archetype quick-picker

| Video is about | Archetype | Signature move |
|---|---|---|
| A product/tool/trend is good, bad, or switching | **Hero Icon** | Giant glossy logo centre, 1-3 word headline |
| A vs B, before/after, migration | **Versus Split** | Split screen, contrasting numbers, X over loser |
| Warning, hot take, reaction | **Face + Object** | Shocked face one side, pointing at object, bold claim |
| Growth, speed, forecast, "AI is accelerating" | **Data Story** | Glowing curve/staircase with one lit data point |
| Collections, tutorials, "build X", roadmap | **Collage Stack** | 4-6 themed items orbiting huge headline |
| Explainer, ending explained, deep-dive | **Cinematic Poster** | Dark dramatic subject, caps title, one coloured label tag |
| Career/study advice | **Minimal Self-Portrait** | Clean light bg, person centred, text behind them, tool icons either side |

Details and layout coordinates for each are in `references/archetypes.md`. Read it before writing the spec.

## Non-negotiable style rules

- **One idea per thumbnail.** 3 focal elements maximum (hero + text + accent).
- **Readable at 168x94 px** (phone feed size). Squint test: if the message is lost, enlarge or delete.
- **Text covers 25-40% of the frame**, heavy sans-serif (Inter Black, Montserrat ExtraBold, Poppins Black, Archivo Black), tight letter-spacing. Pixel/mono fonts only for retro/dev themes.
- **Highlight exactly one word** in a hot colour, or underline it in red.
- **Accent device (pick one)**: red arrow, red underline, red X/strikethrough, cracked glass, glow ring, "SPOILERS"-style tag, countdown/timer badge.
- **High contrast, saturated, clean cutouts** with soft drop shadow or rim light. No muddy gradients, no clutter.
- Safe margins: keep text/faces 5% away from edges; the **bottom-right 12% is covered by the duration badge**, keep it empty.
- Canvas: **1280x720 px, 16:9**, under 2 MB, PNG or JPG.
- Logos: use official marks only as nominative reference to the topic; never imply endorsement. Do not use copyrighted characters, real people's likeness without rights, or misleading/false claims (clickbait must match the video's content).
- Mild censoring with asterisks (e.g. "f**k", "sh*t") is a stylistic option only if the channel tone allows it; default to clean text.

## Thumbnail Spec (output format)

```
THUMBNAIL SPEC
Video: <title>
Archetype: <name>
Emotion/claim: <one line>
Text: "<headline>"  (highlight: <word> in <hex>)
Palette: bg <hex> | primary <hex> | accent <hex>
Layers (back to front):
 1. Background: ...
 2. Hero asset: ... (position, size % of height)
 3. Secondary asset(s): ...
 4. Headline: font, size, position, stroke/shadow
 5. Accent device: ...
 6. Finishing: glow / vignette / grain / drop shadow
AI prompts: <one per asset, from references/prompt-templates.md>
A/B variant: <alternate text + alternate hero>
```

Always offer an **A/B variant** with different text and a different accent colour.

## Rendering a draft (optional)

If a Python environment with Pillow/matplotlib is available:

```bash
python scripts/make_graph.py --style exp --label-start "3 sec" --label-end "17 hrs" --out assets/graph.png
python scripts/compose_thumbnail.py --layout hero --bg "#F5F5F5" --hero assets/logo.png \
    --text "i switched" --highlight switched --highlight-color "#E5322D" --out thumb.png
```

Layouts: `hero`, `versus`, `face-left`, `data`. Run `--help` for all options. Output is a **draft**: final polish (cutout cleanup, glow, 3D logo) should come from an image generator or editor using the prompt templates.

## QA checklist

- [ ] Message understood in under 2 seconds at thumbnail size
- [ ] Text <= 4 words, adds curiosity beyond the title
- [ ] One hot-colour highlight only
- [ ] Hero is the largest element and cleanly cut out
- [ ] Nothing important in bottom-right corner
- [ ] Contrast OK in greyscale
- [ ] Claim is honest relative to the video
- [ ] Looks distinct from the last 3 thumbnails on the channel (consistent *system*, not identical)

## Reference files

- `references/archetypes.md`: layout blueprints for the 7 archetypes
- `references/text-rules.md`: headline formulas, fonts, highlight rules
- `references/palettes.md`: tested colour systems
- `references/prompt-templates.md`: copy-paste prompts for image generators

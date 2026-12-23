# Editorial Information Design

A Codex skill for turning a process, decision or idea into a typography-led graphic. Includes 14 editable layouts, 12 colourways for the Venn diagram, and a local PNG renderer. The examples use a client follow-up question to demonstrate different ways to explain the same topic.

## Two blueprint layouts

| Switchback · five stages | Orbit · six stages |
|---|---|
| ![Terracotta route with five numbered steps](references/switchback.jpg) | ![Six icon-led stages around a cyan ring](references/orbit.jpg) |

## Install for Codex

Clone into an unused skill directory. Use Python 3.10 or later with Pillow and NumPy. If necessary, install the requirements in your preferred virtual environment.

```sh
git clone https://github.com/syzoe/editorial-information-design.git ~/.codex/skills/editorial-information-design
cd ~/.codex/skills/editorial-information-design
python3 -m pip install -r requirements.txt
```

Start a new Codex conversation and try one of these prompts.

> Use $editorial-information-design to make a five-day podcast launch plan in the terracotta Switchback style. Include two actions per day.

> Use $editorial-information-design to show our six-step review process as a blue Orbit diagram. Give each step a distinct icon.

> Use $editorial-information-design to show where customer needs and team expertise overlap. Use the Atlantic palette.

## Try it locally

Run these commands from the repository root. Each output needs a fresh filename.

```sh
python3 scripts/render.py switchback plan.json
# Edit the values in plan.json, keeping the original keys.
python3 scripts/render.py switchback plan.png --copy plan.json
python3 scripts/render.py orbit loop.png
python3 scripts/render.py venn overlap.png --palette "Midnight Neon"
python3 scripts/render.py --help
```

Each PNG is 1800 × 1400. The JSON controls text within fixed layouts. Adjust the Python drawing functions for different geometry, icon choices, or non-Latin fonts. Check the final image for fit after changing copy. See [layout notes](references/design.md) for selection guidance and [SKILL.md](SKILL.md) for the workflow.

## Twelve more layouts

![Roadmap, cycle, funnel, matrix, branching, iceberg, pyramid, Venn, hub and spoke, before and after, equation and bridge](references/Editorial-12.jpg)

## Venn colour studies

![Twelve palette proofs](references/Palette-12.jpg)

[Colour values and contrast measurements](references/palettes.csv)

The bundled [Noto Sans](https://github.com/notofonts/noto-fonts/tree/main/hinted/ttf/NotoSans) Black and SemiBold files are distributed under the [SIL Open Font License](assets/fonts/OFL.txt).

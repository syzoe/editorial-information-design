# Editorial Information Design

**Turn a page of notes into one graphic your audience can follow.**

Give Codex a transcript, a rough outline or a question your clients keep asking. This skill picks a way to explain it, writes the labels and renders a high-resolution PNG for your next workshop, newsletter or video.

[Install for Codex](#install-for-codex) · [Try a prompt](#try-a-prompt) · [Browse the gallery](#browse-the-gallery)

![A cobalt and orange Venn diagram showing how a recurring client question and a practical demonstration become a video idea](references/previews/08-venn.jpg)

## One question, four ways to tell the story

*“I sent a quote and heard nothing back. Should I follow up?”*

The right diagram depends on what you want readers to do next. They might need to understand the hesitation, find better words, choose a format or plan a week of filming.

| **Uncover the concern** · Iceberg | **Show the rewrite** · Before & after |
|---|---|
| [![An iceberg separates the question from a possible fear of sounding pushy](references/previews/06-iceberg.jpg)](references/previews/06-iceberg.jpg) | [![Two versions of the same follow-up message](references/previews/10-before-after.jpg)](references/previews/10-before-after.jpg) |
| **Explore three formats** · Branching | **Plan the week** · Roadmap |
| [![One question branches into a video, a carousel and a message template](references/previews/05-branching.jpg)](references/previews/05-branching.jpg) | [![A five-day staircase from an inbox question to a published video](references/previews/01-roadmap.jpg)](references/previews/01-roadmap.jpg) |

## Install for Codex

Use Python 3.10 or later. Run these commands with your preferred Python environment active.

```sh
git clone https://github.com/syzoe/editorial-information-design.git ~/.codex/skills/editorial-information-design
cd ~/.codex/skills/editorial-information-design
python3 -m pip install -r requirements.txt
```

Start a new Codex conversation. The renderer runs locally with Pillow, NumPy and the bundled Noto Sans fonts.

## Try a prompt

**Let Codex choose the layout**

> Use $editorial-information-design to turn the notes below into one graphic for a workshop. Pick the layout that best explains the main idea. Give me an 1800 × 1400 PNG and the editable text.

**Give it a specific teaching goal**

> Use $editorial-information-design to show a new freelancer how to follow up on a quote. Compare “Have you decided yet?” with “Would it help if I compared the two options?” Explain the difference in one line per side.

**Compare colours**

> Use $editorial-information-design to make a Venn diagram about choosing a video topic. Put frequent customer questions on the left and things I can demonstrate on the right. Show me Atlantic and Midnight Neon with identical wording.

## Browse the gallery

![Twelve editorial examples including a roadmap, cycle, funnel, matrix, branching diagram, iceberg, pyramid, Venn diagram, hub and spoke, before and after, equation and bridge](references/Editorial-12.jpg)

<details>
<summary><strong>Compare all 12 Venn palettes</strong></summary>

![The same Venn design in twelve colour combinations](references/Palette-12.jpg)

[View HEX values and text contrast measurements](references/palettes.csv)

</details>

## Edit the words and render again

From the repository root, export the text of a layout as JSON. Edit the values, keeping the original keys. Each value fills one line.

```sh
python3 scripts/render.py roadmap plan.json
# Edit plan.json before running the next command.
python3 scripts/render.py roadmap plan.png --copy plan.json
python3 scripts/render.py venn overlap.png --palette "Atlantic"
```

Choose a fresh output filename for each run. The renderer produces 1800 × 1400 PNGs. Palette presets apply to the Venn layout. To change the geometry, icons or typeface, adapt a working copy of the renderer. For non-Latin text, choose a font that covers your script and check the line breaks.

[Skill workflow](SKILL.md) · [Layout guide](references/design.md) · [Noto Sans font licence](assets/fonts/OFL.txt)

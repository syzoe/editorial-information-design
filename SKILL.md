---
name: editorial-information-design
description: Turn a brief, transcript, process or framework into a static, typography-led editorial infographic or full-screen explainer graphic. Use for process blueprints, decision diagrams, print-style visual summaries, palette studies and requests for the terracotta Switchback or blue Orbit style.
---

# Editorial information design

Produce the finished graphic in the requested language and size. Default to a single 1800 × 1400 PNG when no format is specified. For a video frame, use the actual frame ratio and recompose the design for it.

## Choose a visual argument

Write the takeaway in one sentence. Identify the relationship the reader needs to see. Follow an explicit style request first. Consult [layout notes](references/design.md) and view only the relevant reference sheet.

- **Five numbered stages with room for detail** → [switchback](references/switchback.jpg), the terracotta blueprint with a 3 + 2 return path.
- **Six repeating stages with icons** → [orbit](references/orbit.jpg), the slate and cyan blueprint with a clockwise ring.
- **Other relationships** → [twelve editorial layouts](references/Editorial-12.jpg). Choose roadmap, cycle, funnel, matrix, branching, iceberg, pyramid, venn, hub-and-spoke, before-after, equation or bridge.
- If the content needs a different node count, change the geometry in a working copy. Preserve the user's facts, stage order and meaning. Never invent steps, metrics, quotes or endorsements to fill space. Mark illustrative content as an example when readers could mistake it for evidence.

## Prepare and render

Use the bundled renderer for matching compositions. Resolve the skill root from this file. Use a fresh working directory for output. Python 3.10+, Pillow and NumPy are required. Font files are bundled for Latin text. For other scripts, use a suitable installed font with verified glyph coverage in a working copy and check line breaks visually.

1. Run `python3 <root>/scripts/render.py orbit draft.json` with the chosen layout. Read the extracted lines and inspect the corresponding sample.
2. Edit the JSON **values**. Keys identify the original lines. Each value occupies one line, and a repeated key changes every occurrence. Leave keys intact. Review the entire mapping to remove unrelated sample copy. Keep verb headings brief. Preserve exact user wording where requested.
3. Run `python3 <root>/scripts/render.py orbit graphic.png --copy draft.json`. For Venn, add e.g. `--palette "Atlantic"`. See [colour roles](references/palettes.csv) and [colour proofs](references/Palette-12.jpg). Respect supplied colours and distinguish meaning through words or shapes as well.
4. For custom artwork, output ratios or long copy, adapt the layout function and its data in an isolated copy of the skill. Check fixed positions, figure labels, rule lengths, arrow direction, icon meaning and type sizes after any change. Preserve originals.

## Proof and deliver

Open the exported graphic at reading size and inspect the reduced view. Follow the reading path, confirm visible labels against the source, and check for clipped words, missing glyphs, collisions, weak contrast and stray sample text. Correct issues and render to a new filename. Confirm output dimensions. Return a preview and the finished file. Include editable copy or source when requested.

# README diagrams

The README uses the workflow diagram. The other figures are available here for reference. The routing
diagram maps a task to its specialist. The setup diagram separates files on disk
from the apps you connect through MCP.

| Diagram | HTML preview | SVG |
| --- | --- | --- |
| Brief, HTML/CSS prototype and Penpot handoff | [workflow.html](workflow.html) | [workflow.svg](../images/workflow.svg) |
| Task-to-skill routing | [routing.html](routing.html) | [routing.svg](../images/routing.svg) |
| Installed files and app connections | [setup.html](setup.html) | [setup.svg](../images/setup.svg) |
| Penpot system and Review lifecycle | [penpot.html](penpot.html) | [penpot.svg](../images/penpot.svg) |

These are schematic illustrations, not screenshots of the apps. The workflow uses the palette of the Design cover. The other figures use the
Corporate palette. All have English labels, accessible titles and descriptions.
System fonts keep them usable offline: Arial/Helvetica for labels, Georgia for
titles and a system monospace face for code. The figures make no font requests;
type metrics can vary by platform.

The Penpot figure shows how reusable parts support current screens and how an
operator decision resolves a proposal.  Detailed rules
live in [system and asset management](../../skills/design/references/system.md).

Edit [workflow.svg](../images/workflow.svg) directly. Run
`python3 -B scripts/build_figures.py` from the repository root to embed it in
the HTML preview and rebuild the other figures. Export only the three other SVGs with Diagram Design's `export_svg.py --system-fonts`
helper. Diagram Design is a separate authoring tool for these illustrations; the
Design workflow installer does not install it.

The Google DESIGN.md and Awesome Design MD entries are reference resources.
See the skill's routing and compatibility documents for the full instructions.

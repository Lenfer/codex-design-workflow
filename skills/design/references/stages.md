# Stage handoffs

## Concept in HTML/CSS

Start from the product scenario, real copy, brand materials, existing decisions and
constraints. For an ongoing project the direction is already selected. Offer a
proportionate number of directions only if a material choice remains unresolved.

Use Frontend Design as the default lead, or select Taste after checking its strong
layout constraints. UI/UX Pro Max can answer specific questions; Awesome Design MD
can supply references. Their suggestions must fit the product.

In the HTML/CSS prototype show composition and character at target sizes. Distinguish reference
images, photographs and concept renders from final UI assets. Keep provenance,
resolution and licenses for important resources. Do not invent product facts from
stock images or another company's website.

Define what motion communicates and how it responds to the user. Key states or a
small reproducible prototype may suffice; a static board does not prove animation.
Create vector icons and artwork as SVG. For raster assets use ImageGen, following
its native skill when available. Preserve source files and add them to Penpot at stage 7.
Check sets for consistent geometry, stroke weight, palette and readability at
target sizes. Generated artwork does not replace editable UI.

Hand off the chosen composition, size relationships, colors, typography, original
assets, target sizes/states, motion character, decisions and open questions.
Save the prototype and previews. Wait for explicit acceptance before
starting a new system in Penpot.

## System and assets: Penpot

Read [system and asset management](system.md) for decomposition, Review lifecycle,
component dependencies and navigation. Apply that procedure during each Penpot task.

Confirm the current file, page, libraries and authorized scope. Use the latest
concept and user decisions. Reuse and extend an existing system.

- Tokens: semantic colors/themes, type scale, spacing, dimensions, radii, borders
  and depth. A stored numeric value does not prove a token binding.
- Assets: originals and derivatives, roles/states, sizing, scaling, transparency,
  provenance and license. Raster assets are valid; UI text and controls stay editable.
- Components: reusable parts, instances, actual states and variants. Theme, Size
  and State are separate axes; a color variant does not replace hover/error.
- Pages: shell, navigation, meaningful empty/loading/error/success states, long
  content and target sizes. Themes should preserve geometry and shared grid anchors.
- Motion: states, triggers, direction, timing/easing or spring, interruption and
  reduced-motion alternative.

Check instance restrictions before reparenting/removing; do not detach a whole
library to work around one operation. Resolve the correct Penpot instance before
writes. Check exported renders, actual fonts and character coverage, overflow,
baselines and themes. Verify persistence by readback/reopening after major changes.
A native archive may omit fonts; do not assume portability.

Hand off current screen/component IDs, viewport and state, tokens, source assets,
responsive rules, motion specification and exceptions. Use existing project records.

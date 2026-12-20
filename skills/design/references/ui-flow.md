# From a brief to a tested interface

For a new interface, start with the brief. For an existing one, find the latest
accepted artifact and start at the earliest affected decision. Keep a small fix
local and test the states it can affect. In an explicitly isolated trial, use
only the supplied product material and the owner's answers. Disclose any prior
product context that was already visible. Respect the environment's rules.

## Placement

Check the accepted design, navigation, implementation and project decisions
for related actions and data. If the location is ambiguous, present options
and a recommendation. If no location fits, identify how to enter a new screen.
Wait for the owner to choose in either case.

## Decisions and records

Use the project's documentation conventions and documentation skill where
specified. Otherwise use Markdown. Record the inputs, version, artifact links,
checks, decisions and remaining questions at each step. Keep requirements,
proposals, accepted designs and verified behavior distinct.

Explain alternatives through a user action. Recommend one and show its tradeoffs.
Ask only questions whose answers affect the current decision. Let the owner
accept parts or the whole set. Follow the [acceptance rules](../SKILL.md#explicit-operator-acceptance)
after each presentation. On rejection, clarify the reason. Revise the earliest
affected artifact, update its dependents, check them and present them again.

## 1. Business brief

Read the supplied notes, dictated brief or change request. Extract the goal,
actors, constraints and one end-to-end scenario. Separate business rules from
layout guesses and previous experiments. Check the summary against the source.
Resolve questions already answered there. Flag contradictions, ask about blockers
and assign each deferred question to the stage where its answer matters.

Summarize the task and propose the first scenario. If references are needed and
their source is undecided, ask whether the owner will provide examples, wants
you to research them, or prefers both. Wait for that choice before research,
palette selection or drawing. Reuse an existing answer or explicit search request.
For supplied examples, establish which traits to keep or avoid.

## 2. App-wide UX specification

Use the [linked UX and UI specifications](ux-ui.md) throughout the workflow.

For every critical action, record its source requirement, object, initial state,
actor, allowed and forbidden actions, outcome and verification method. Check
for missing requirements and invented capabilities. Resolve blockers now.
Record typical and extreme data ranges from the brief.

Keep one UX specification for the app. Record shared behavior once and
link to exceptions. For every affected state, trace all entries, exits,
in-place actions, automatic events, back navigation and recovery. Check both
directions against neighboring screens. Flag unreachable states, missing
returns and dead ends. Resolve layout blockers before sketching. Mark
other unknowns as TBD and record when they need a decision.

## 3. References

Search by action and difficult state. Prefer UI catalogs and available connectors.
Inspect actual interfaces in BrowserOS Neo following the environment rules.
Keep private data out of external queries. Report unavailable access and offer
a permitted alternative. Search snippets alone cannot establish visual details.

Show UX patterns for the actions first. When the style is open, place five to
seven distinct visual directions together on one board before sketching.
Identify gaps if fewer examples can be verified. For each, record the source,
date, visible example or link, useful technique, benefit and risk. Separate
interaction choices from aesthetic preferences. Recommend what to keep and
what to omit. Wait for the owner's choice. If none fits, clarify why and
change the search. Finalize type and color after the wireframe.

## 4. Monochrome sketch in HTML/CSS

Build a standalone sketch with realistic content. Compare alternatives on
the same data when a meaningful choice exists. Check key paths and recovery
in BrowserOS Neo at target sizes. Verify that the next action is apparent
without color. Save the HTML/CSS source and a screenshot with its viewport size. Set rules for wrapping, revealing full values, scrolling, empty data and unavailable actions. Wait for approval and link the sketch to the UX specification.

## 5. App-wide UI specification

Maintain one UI specification for the app. For each affected screen record
regions, content, reading order, controls, states, focus and narrow layouts.
Link actions to UI elements and back with stable IDs or direct links. Update
the same sections with approved tokens, variants, icons and Penpot references.
Keep both specifications consistent as decisions change.

## 6. Visual concept in HTML/CSS

Create a standalone prototype and check it in BrowserOS Neo.
Apply the chosen examples to the same accepted fragment. Compare hierarchy,
density, typography and color. Check contrast, readability, focus and state
cues independent of color. Ask what the viewer notices first. Record the
selected direction and semantic token roles.

After your own design, an optional comparison in Lovable or UX Pilot may help
resolve a specific choice. Use only available credits and authorized inputs.
Do not purchase anything. Continue without an external service if unavailable.
If an external design is chosen, measure its grid, spacing, type and states.
Apply the selected changes to the prototype and obtain explicit approval.

## 7. Design system in Penpot

Confirm the target file, page and library through Penpot MCP. If unavailable,
report the limitation and stop dependent work. Compare a native component
render with the accepted prototype at the same scale and with the same data.
Check type, icons, dimensions, spacing and states. Show a clean comparison,
mark differences separately and get agreement on deviations.

Build the smallest reusable set for the scenario in Penpot. Separate raw values,
semantic tokens, text styles and components. Define purpose, visible labels,
accessible names, variants, keyboard behavior, constrained widths, long text,
scrolling, empty states, errors and reasons for disabled actions.

Look for an existing component or variant first. Explain any new one. On the
second use of a local detail, create a shared component and replace both uses
with instances. Document justified exceptions. Present the kit for approval.

## 8. Assemble screens in Penpot

For each region, specify its data, reading order, component variant, action,
response and narrow layout. Verify the file and page before writing through
Penpot MCP. Stop dependent work and report a missing connection. Assemble
editable instances. Show wide and narrow views, labeling assumed sizes.

If an external comparison is requested at this stage, show your own design first.
Follow the credit and data-sharing rules in stage 6. If the owner selects an external
reference, transfer its measured values to editable tokens and components.
Compare native renders side by side at the same size, scale and data. Mark differences
separately, record accepted deviations and repeat the affected checks and acceptance.

## 9. Verification and handoff

Check the actual render against the UX specification. Inspect geometry,
clipping, labels and state coverage. Distinguish visible mockups, interactions
that were exercised and behavior that still requires implementation.

### Data stress test

Before handing off screens, test all target sizes. Label assumptions about
unknown limits. Keep the approved ordinary state as a control.

1. Use independent copies with identical fixtures across sizes. Change one
   input at a time, then combine long content with peak density.
2. Try zero, one, typical, the first item beyond the visible area and the
   specified maximum. Include unbroken names, long input and multi-digit counts.
   Distinguish an empty collection from a missing field or attachment. Populate
   real rows. Check the first, middle and last rows, selection and access to
   creation controls. A changed counter alone is insufficient.
3. Exercise applicable errors, simultaneous blockers, stale records, an external
   update while typing and an event arriving after review. Check action availability,
   draft preservation and recovery. Explain cases that do not apply.
4. Capture native renders. Measure bounds, collisions, clipping, visibility of
   key actions and consistent values. Check the control again. Show paired
   sizes with problem areas marked. Label manually constructed states and
   checks that depend on a running app.
5. For each fixture and size, record expected and observed results, evidence,
   remedy and one outcome from **pass**, **defect**, **missing state** or
   **untested**. Hold the affected handoff for data loss, blocked essential
   actions or incorrect permission to proceed. With approval, fix the shared
   component, rerun affected cases and the ordinary control, then attach results.

### Reuse and delivery

For a library handoff, test two instances on a second in-scope screen or a
clearly labeled test board. Change a copy of the master. Confirm both instances
update and unrelated elements remain stable. Reopen and verify links, owner
access and rendering. Report any unverified conditions.

After explicit acceptance, keep editable sources and update navigation. Mark
superseded designs as historical. Deliver the brief, linked UX and UI
specifications, library version, page and board IDs, named tokens, styles,
components, states, sizes, asset sources, checks, limitations and open
questions. End the design task at this handoff.

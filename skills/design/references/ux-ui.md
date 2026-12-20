# Linked UX and UI specifications

Maintain one UX specification and one UI specification for the app. Find their current entry points or create two linked sections in the project's usual format. A screen brief can be an excerpt. Record shared behavior once and link the exceptions.

The UX specification describes goals, entry points, actions, transitions and outcomes. Start with the business rules before sketching. The UI specification records how each action or state appears. After layout approval, describe screen regions, content and reading order. As the concept and components are accepted, add tokens, variants, labels, icons, focus, sizes, responsive behavior and Penpot links. Use stable IDs or direct links in both directions.

## Trace an action

- Identify the actor, goal, object, entry point and initial state.
- Record the trigger, including in-place actions, menus, keyboard commands, gestures and automatic events. Specify when actions are available, hidden or disabled and how the user learns why.
- Describe the immediate response, waiting state, outcome, destination and changes to data.
- Trace back, close, cancel and recovery. Check drafts, selection, scroll position, focus and retry.
- Link the source requirement, target state and UI element. Give an observable result for verification.

For frequent or critical tasks, follow the path from entry to outcome. Count required actions, repeated input, waits and detours. Compare with a shorter path that preserves required checks. Report timing only if measured. Check whether the next step and outcome are apparent, terms are consistent, returning preserves context and errors can be prevented or corrected. Check keyboard access, visible focus and feedback independent of color.

## Resolve unknown behavior

Consult the business rules, related flows, mockups and accepted decisions. If the answer affects a current choice, ask a focused question with options and a recommendation. Pause dependent work. Otherwise record a TBD in the UX specification with the affected links and the stage that needs an answer. Reference it from the UI specification. Keep internal markers out of the product. Once decided, update both descriptions and recheck related paths.

For example, a visible attachment might open a preview, download or launch an external app. Check existing behavior for that file type. If the owner chooses an in-app preview, specify how closing it restores the tab and draft, what happens if access expires, and how the row shows loading, errors and unavailable actions. Check whether a historical revision can still be opened during review.

## Verify the links

Trace affected routes in both directions, including neighboring uses of the same object. Confirm the destination handles entry, data and return. Identify unreachable states, dead ends and missing recovery. Match every action to an available control and every interactive element to its behavior. Check consequences and permissions across sections. Resolve discrepancies or record the open question. At handoff list remaining TBDs and limits of the checks.

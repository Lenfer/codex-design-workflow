# Codex Design Workflow

![Design — A UI workflow for Codex](docs/images/design.svg)

Take a screen from a rough idea to an editable Penpot design with `$design`.
Try the layout in your browser before picking colors. Then change a shared
component once and see how it holds up across screens, themes and real data.

[Review an existing interface](#design-review) · [Try an example](#try-a-project-board) · [Inside Penpot](#what-stays-editable-in-penpot) · [Skills](#which-skills-does-codex-use) · [Install](#install)

## Design Review

> Use $design for a Design Review of the request queue. How does a dispatcher
> find the most urgent request on a phone?

You can review a whole app, a flow or a single page. Codex traces the current
experience and records it in linked UX and UI specifications. The existing
interface is the first reference. If you supply only a screenshot, the review
identifies visible details and flags interactions that still need checking.

Choose which recommendations to pursue and in what order. For example, a change
to queue navigation starts with the UX flow. A change to the urgency label can
start with the existing row component. Compare each proposed design with the
baseline at the same size and with the same data, then accept it, reject it or
request another iteration. [Read the review workflow](skills/design/references/design-review.md).

## Try a project board

> Use $design to help a reviewer open a task without losing their place
> in the queue. Keep the selected task and scroll position when they return.
> Show me a monochrome HTML/CSS sketch first. Wait for my approval before
> styling it in HTML/CSS. Move to Penpot only after I approve the concept.
> Test empty, single-task and 50-task queues at desktop and phone widths.
> Include a long filename. Stop at the editable Penpot handoff.

Where should the task open? A side panel may work on a laptop. On a phone,
a separate view needs a clear way back. Codex checks the existing navigation
first. If several places make sense, it recommends one and asks you to choose.

[![From brief to editable screens. A reviewer returns to the selected task. The sketch becomes an HTML/CSS prototype, then a Penpot component bound to a selection color.](docs/images/workflow.svg)](docs/images/workflow.svg)

## What you review

**1–3 · Decide how the task should work.** Codex turns the brief into a
scenario and updates the app’s UX specification. For the board, that means
recording how reviewers enter a task, return to the queue and recover from
an error. Bring your own examples, ask Codex to find them or combine both.
If the style is open, compare five to seven visual references on one board.

**4–6 · Review the same screen twice in HTML/CSS.** First, try the monochrome sketch
with realistic content. Once you approve the layout, Codex links the app’s
UI specification to the UX flows, marks unresolved behavior as TBD and
adds type, color and focus states to the prototype. Codex checks the prototype
in BrowserOS Neo and waits for your approval before moving to Penpot.

**7–9 · Test the queue in Penpot.** Codex builds the tokens
and components in Penpot, then assembles the screens from instances.
Can you still reach **New task** when the queue is full? Does a long filename
cover the action next to it? Codex compares each case with an ordinary queue
at every target size and repeats the checks after a fix.

You can accept, reject or request changes at each review. If only the type
needs work, the approved layout stays in place. For a small change to an
existing system, start with the affected component.

The handoff links the UX and UI specifications to editable screens, tokens,
component variants, source artwork, test results and known limitations. Building and testing the running
app is a separate task.

## What stays editable in Penpot?

Suppose the selected task is hard to spot in dark mode. Where do you change
its color? Start with the row component in your Penpot library.

| Part | Where it lives | What you can change |
| --- | --- | --- |
| Selection color | A semantic token such as `row.selected` | Give the same role a different color in each theme. |
| Task row | A reusable component with state variants | Adjust the selected state without changing hover or keyboard focus. |
| Review queue | Instances of the row on each screen | Try the new selection color with short titles, wrapped text and a full queue. |

A token names a decision. A binding connects that decision to a property.
Two rows can look identical today even if one uses `row.selected` and the
other has a fixed fill. Change the token tomorrow and only the bound row
follows. Codex checks those connections and flags fixed values at handoff.

The same approach applies to spacing, type, radii and other shared values.
Design starts with the project’s existing library. It keeps source artwork
alongside the system and leaves labels, controls and layout editable.
[See how components and reviews work in Penpot](skills/design/references/system.md).

## Which skills does Codex use?

You call `$design` once. Codex picks a lead for the stage and brings in a
specialist when a specific decision calls for one. Your approved design
system takes priority throughout.

| Decision on the board | What helps and why |
| --- | --- |
| Should closing a task restore the selection? | **UI/UX Pro Max** helps evaluate navigation and recovery patterns against the reviewer’s workflow. |
| How should a busy queue read at a glance? | **Frontend Design** guides hierarchy, composition and visual emphasis. For a product website, **Taste** offers an alternative set of layout and typography rules. |
| What breaks on a phone? | **Impeccable** helps audit the narrow layout for clipped actions, crowded controls and missing states. |
| What if the reviewer switches tasks mid-transition? | **Emil Kowalski’s skills** guide interruptions, gestures and reduced motion. |
| How do we explain the design to the next person? | **Google DESIGN.md** gives design decisions a written format. **Awesome Design MD** supplies examples to study when choosing a direction. |

The installer keeps the seven original sources in a separate library and
checks their versions and file hashes. The team can review updates between
stages without changing the rules halfway through a design.

[Routing guide](skills/design/references/routing.md) · [Pinned versions](skills/design/sources.lock.json) · [Credits and licenses](THIRD_PARTY.md)

**Recommended models.** Use **GPT-6.3 Astra Medium** for the brief, UX,
references, monochrome sketch, UI specification and Penpot assembly.
Use **GPT-6.3 Astra Max** for the visual concept and final visual review.
The installer leaves your model settings alone.

## Install

You need Codex, Git and Python 3.9 or later. The installer has been tested on
macOS. Linux, Windows and WSL still need separate validation.

Paste this into Codex in your project or use the [full setup prompt](prompts/INSTALL.md).

```text
Set up https://github.com/Lenfer/codex-design-workflow using prompts/INSTALL.md.
Inspect the installer and show me the plan. Install Design and its pinned
sources for this project. Help me pair BrowserOS Neo and verify live access.
I'll set up Penpot. Preserve my existing skills and Codex settings.
```

<details>
<summary>Install from the command line</summary>

```bash
git clone https://github.com/Lenfer/codex-design-workflow.git
cd codex-design-workflow
python3 -B install.py plan --target /absolute/path/to/your-project
python3 -B install.py install --target /absolute/path/to/your-project
python3 -B install.py doctor --target /absolute/path/to/your-project
```

Replace the target path with your project directory. For a personal
installation across projects, replace `--target /absolute/path/to/your-project`
with `--user` in all three commands.

The project install places the skill in `.agents/skills/design/` and
the seven pinned sources in `.design-workflow/library/`. Keep these local
files out of Git by adding the following entries to your project’s `.gitignore`.

```gitignore
.design-workflow/
.agents/skills/design/installation.json
```

The installer verifies hashes and reports conflicts. If you have local
edits, save them before upgrading. For an offline install, pass
`--source-cache /path/to/releases` with an `<id>/<commit>` directory for
each pinned source.

</details>

### Connect the apps

Pair BrowserOS Neo with Codex for web research and prototype checks.
Connect Penpot to the file you intend to edit. Run a read-only check in
each app using the [connection guide](docs/SETUP.md). The `doctor` command
only verifies files on disk.

<details>
<summary>Check installed sources and available updates</summary>

Run these commands from the project root for a project installation.

```bash
python3 -B .agents/skills/design/scripts/library.py status
python3 -B .agents/skills/design/scripts/library.py resolve emil
python3 -B .agents/skills/design/scripts/library.py check-updates
```

The update check compares upstream revisions without replacing files.
Keep the same versions until you finish the current design stage.

</details>

[Validation results](docs/VALIDATION.md) · [Diagram source](docs/images/workflow.svg) · [MIT license](LICENSE)

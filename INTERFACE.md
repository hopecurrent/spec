# The owner uses a program by voice first

*Part of the spec; README.md names the version. The owner's words, Oct 31, 2026 (tidied,
nothing else changed):*

> I am not a typer. I am not a clicker. I do not like doing small technical digital movements
> with my hands. I can use my voice fairly well, and I can make broad strokes with my mouse
> easily. So these apps are all built around that.
>
> For accessibility, following the platform, whether that's the web or Windows, is an extremely
> important thing to do. A tool like a screen reader reads semantics within the program itself,
> and the program reflecting how it behaves to that tool is really important to do in our
> software as well. Otherwise I can't use it.
>
> Platform human interface guidelines are followed. Keep them up to date. Ensure that the date
> of those documents is close to today. And always be looking at modern design trends and what's
> going to work. The interface that I really want is voice, and potentially moving my hands and
> broad swipes. Mouse and keyboard doesn't work so well right now. I don't even know if we have
> video. But we've got voice, so let's use that as much as we possibly can.

These apply to every program, page, and tool the owner uses, and to how a session works with the
owner (WORKING.md, section 1). A session reads this file and DESIGN.md, section 4, together; where
they seem to differ, this file is about how the owner uses a program, and DESIGN.md is about anyone
else a program serves.

## 1. The principles

- **Voice is the interface.** The owner can do everything a program does by voice. Broad mouse
  strokes come second. Typing and small, precise clicks are never required.
- **The platform's accessibility is the contract.** A program describes itself to the platform
  in the platform's own terms (UI Automation on Windows, the accessibility tree on the web), so
  the owner's tools (Voice Access, Narrator, the owner's own voice programs) can read and drive
  it. Unless the platform has that description right, the owner cannot use the program at all.
- **Every program follows the platform's own guidelines, at their current version**, each with
  the date a session last checked it (section 5). A session checks again any guideline not
  checked in 90 days before more interface work.
- **Nothing low level, ever.** Settings, setup, install, and start at sign-in are the program's
  own work, done by voice or from its own interface (WORKING.md, section 1).

## 2. The inputs, in the owner's order

| input | what the owner uses it for | what is never asked of it |
|---|---|---|
| **Voice** (speech, and where a program offers them, whistles) | every action, every setting, every answer to a question; hearing what happened | exact phrasing the owner must remember; spelling things out |
| **Broad strokes** with the mouse | a large target, a wide swipe, a screen edge, or a corner | small targets, double-clicks, hover-only controls, precise drags, right-click-only menus |
| **Keyboard** | only what the owner's voice tools send for them (Voice Access and Narrator drive programs through it) | typing; a key combination the owner must press |
| **Camera, hand gestures** | not available yet. When there is one, it comes in as a proposal | |

## 3. The rules

Each rule's source is the owner's words of Oct 31, quoted at the top, unless the rule names
another; each rule cites the platform's own rules beside it.

**accessibility-every-action-by-voice.** The owner can take every action and change every setting by voice, not
only the common ones. A program that has only a menu, a button or a file for something has a
gap; its DESIGN.md lists the gap as a departure until the program closes it. *Why:* voice is the
owner's main input, so an action reachable only by a menu or a button is out of the owner's
reach. *Source:* the owner, Oct 31 ("The interface that I really want is voice"). *Checked by:*
`accessibility-tested-with-voice-and-screen-reader`. *Not yet checked.*

**accessibility-no-typing-required.** Nothing requires the owner to type, whether a name, a path, a search, or a value.
Where the program needs text, the owner dictates it or picks it from what the program already
knows, or the program fills it in. *Why:* typing is slow and hard for the owner; dictating,
picking, and having the program fill in a value are not. *Source:* the owner, Oct 31 ("I am not
a typer."). *Checked by:* `accessibility-tested-with-voice-and-screen-reader`. *Not yet checked.*

**accessibility-large-targets-44px.** Anything the owner can point at is large, with primary actions far larger than
WCAG 2.2's 24 by 24 px floor (2.5.8), and nothing the owner uses below 44 by 44 px (*proposal*).
A drag or swipe is broad, never precise, and never the only way (WCAG 2.5.7, 2.5.1). No
double-click, hover or right-click is the only way to anything. *Why:* the owner makes broad
mouse movements easily and small, precise ones only with difficulty. *Source:* the owner, Oct 31
("I can make broad strokes with my mouse easily."); WCAG 2.2. *Checked by:* an accessibility
scan for target size; review. *Not yet checked.*

**accessibility-label-in-name.** A control's name is what it shows: its accessible name contains its
visible label, so "click Next chat" works (WCAG 2.5.3). Names are short, sayable words, unique
on the screen, without the role in them ("Stop", not "Stop button"). A control with only an icon
gets a name. Names come from the same strings as the visible text, translated with them. *Why:*
Voice Access clicks by the name it reads. *Source:* WCAG 2.5.3; the owner, Oct 31. *Checked by:*
Accessibility Insights or axe on every change. *Not yet checked.*

**accessibility-name-role-value.** Every element tells the platform its name, its role, its value and
state, and the actions it supports (WCAG 4.1.2; on Windows, UI Automation's properties and
control patterns). A change the owner should know of raises the platform's event, so Narrator
says it and Voice Access sees it (section 4). *Why:* the owner's voice and screen-reader tools
work only through the platform's accessibility interface, so an element missing from that
interface is out of the owner's reach. *Source:* the owner, Oct 31 ("Otherwise I can't use
it."); WCAG 4.1.2. *Checked by:* a test that reads the program's accessibility tree and fails a
nameless control. *Not yet checked.*

**accessibility-audible-feedback.** The owner may be across the room, so a program answers by sound: a
short cue or words when it heard, when it acted, when it could not. Anything shown is also
exposed to the platform, so a screen reader can say it. *Why:* an answer the owner cannot hear
was not given. *Source:* the owner, Oct 31. *Checked by:* `accessibility-tested-with-voice-and-screen-reader`. *Not yet checked.*

**accessibility-undo-over-confirmation.** Speech is misheard sometimes. Undoing an action by voice ("back",
"undo") is as easy as doing it, in place of an "are you sure?" guard (DESIGN.md,
`user-free-to-leave`). Where an action cannot be undone (deleting for good, sending a message), the
program names the action first and waits for a spoken yes. *Why:* a confirmation costs every
time; an undo costs once. *Source:* the owner, Oct 31. *Checked by:* review. *Not yet checked.*

**accessibility-lists-own-voice-commands.** A program can say its own commands when asked, as Windows' Voice Access
does with "What can I say?". The program understands varied phrasings of a command, not one
fixed phrase. *Why:* "exact phrasing the owner must remember" is never asked of voice (section 2).
*Source:* the owner, Oct 31; Voice Access. *Checked by:* `accessibility-tested-with-voice-and-screen-reader`. *Not yet checked.*

**accessibility-no-time-limits.** Nothing times out on the owner (WCAG 2.2.1). A wait the program needs is
adjustable or long enough not to matter. *Why:* speech takes the time it takes. *Source:* WCAG
2.2.1. *Checked by:* review. *Not yet checked.*

**accessibility-follows-system-settings.** A program follows, rather than overrides, high contrast,
text size, display scaling, reduced motion, and the system's light or dark theme. *Why:* the
owner set them once. *Source:* Microsoft, "Accessibility overview"; WCAG 1.4.4, 1.4.10, 2.3.3;
the owner, Nov 8 (reduced motion: "Just follow the platform settings"). *Checked by:* review
with each setting on. *Not yet checked.*

**accessibility-no-commands-or-files-for-owner.** The owner is never asked to run a command, open a terminal, edit a settings file or run a script, in
the program, in a doc, in a README or in a session's reply. Install, uninstall, start at sign-in,
updates and every setting are the program's own work. Only the program writes a file that keeps
settings (DESIGN.md, principle 3). When something needs the owner's hands once (pressing play
in a program, a key's touch), the request is one broad action, said plainly, and a voice or whistle
shortcut for it follows. The one open exception is the worker's approval code, which a session
relays when the key does not answer (WORKING.md, `git-push-only-own-branch`). *Why:* setup, settings, and install are
the program's own work, and asking the owner to run a command or edit a file is a poor user
experience. *Source:* the owner, Oct 31 ("that is not a good user experience. The app should do
those things on install or uninstall"; "That kind of stuff is way too low level."). *Checked by:*
review of replies and READMEs; a blocked-term check for command lines in a reply is the smallest.
*Not yet checked.*

**accessibility-tested-with-voice-and-screen-reader.** A session tries a change to anything the owner uses the way the owner uses
it: the main tasks done by voice alone (Voice Access "click <name>" works without the number
overlay), and with Narrator, which must read every control's name, role, and state. The session
records the result like any test (WORKING.md, section 6); what can run by itself does (section 4,
"Testing"). *Why:* "Measured, not assumed." *Source:* the owner, Oct 31. *Checked by:* the
record. *Not yet checked.*

## 4. What this takes, by platform

### Windows

From Microsoft Learn's Windows app design and accessibility pages (section 5).

- **Use the platform's controls.** They bring UI Automation with them: name, role, keyboard
  access, high contrast. A control drawn by hand needs an automation peer or provider that says
  all that, and a test that checks it.
- **Names.** Every element that means something or that the owner can use has an accessible
  name. Text
  controls take theirs from their text; a form field takes its label's (`LabeledBy`); an image
  or an icon button gets `AutomationProperties.Name` (or the toolkit's own). No role words
  in a name. A longer explanation goes in `HelpText`, read on demand. Decoration stays out of
  the control and content views (`AccessibilityView`).
- **Events.** When something changes, the program raises the matching UI Automation event (focus, a
  property, structure, a notification), so Narrator and Voice Access keep up.
- **Keyboard.** The keyboard reaches and invokes every action, in a logical order,
  with no trap: the owner's voice tools work through it.
- **The tray.** A tray icon is a Win32 notification icon; its menu is a native menu and is
  accessible as such. A tray menu is not voice: whatever it does is also a word.
- **Driving another program** (a voice program driving a chat app): through UI Automation and the
  inputs Windows documents, the same way Voice Access would, never by a private channel
  (DESIGN.md, principle 7).
- **Testing.** Accessibility Insights for Windows (FastPass, Live Inspect) on every change to
  what the owner sees; Narrator on the main tasks (Microsoft's procedure, "Accessibility
  testing"); Voice Access on the main tasks. A test that reads a program's UI Automation tree
  and fails a nameless control can run by itself, and should.

### The web

- **Native HTML first.** A `button` is a button; ARIA only where no element fits, and then as
  WAI-ARIA 1.2 and the ARIA Authoring Practices say.
- **WCAG 2.2, level AA** at least, with the owner's rules in section 3 where they ask for more
  (target size, no typing).
- **Every control's accessible name contains its visible label** (2.5.3); headings and
  landmarks give the page a shape a screen reader can walk; focus is visible.
- **Testing.** Accessibility Insights for Web (FastPass) or axe on every change; Narrator with
  Edge and Voice Access with Edge on the main tasks.

## 5. The guidelines, their versions, and when a session checked them

**accessibility-guidelines-checked-within-90-days.** Each source below carries its own version or date and the day a session last
checked it by opening the source itself. A session checks again any source not checked in 90
days before more interface work (*proposal*: 90 days), and a newer version replaces the row; the
session reads what it changes and carries that into the rules before this section. For a source
whose own date is more than a year old, the session looks for a successor. `tests/test_spec.py`
holds this: it reads the table below and fails once a row was last checked more than 90 days
ago, or was never checked. *Why:* a guideline moves, and a program built to an old one fails the
owner's tools. *Source:* the owner, Oct 31 ("Keep them up to date. Ensure that the date of those
documents is close to today"). *Checked by:* `tests/test_spec.py`.

| source | version or date | checked | what the org takes from it |
|---|---|---|---|
| [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | W3C Recommendation, 2024-12-12 | 2026-10-31 | the standard, level AA and the owner's rules beyond it |
| WCAG 3.0 | Working Draft, 2026-09-10 (from secondary sources, not yet at W3C) | 2026-10-31 | watched only; W3C's advice is to keep meeting WCAG 2.2 AA |
| [WAI-ARIA 1.2](https://www.w3.org/TR/wai-aria-1.2/) | W3C Recommendation, 2023-06-06; 1.3 a Working Draft, 2026-06-04 | 2026-10-31 | roles, states, and properties on the web |
| [Design Windows apps](https://learn.microsoft.com/en-us/windows/apps/design/) | Microsoft Learn, 2026-10-07 | 2026-10-31 | Windows' design guidelines: layout, navigation, commanding, motion, usability |
| [Accessibility overview, Windows apps](https://learn.microsoft.com/en-us/windows/apps/design/accessibility/accessibility-overview) | Microsoft Learn, 2026-08-21 | 2026-10-31 | UI Automation, assistive technology, high contrast, text |
| [Expose basic accessibility information](https://learn.microsoft.com/en-us/windows/apps/design/accessibility/basic-accessibility-information) | Microsoft Learn, 2026-08-29 | 2026-10-31 | names, roles, values, `LabeledBy`, `HelpText`, tree views |
| [Accessibility testing, Windows apps](https://learn.microsoft.com/en-us/windows/apps/design/accessibility/accessibility-testing) | Microsoft Learn, 2026-07-22 | 2026-10-31 | Accessibility Insights, Narrator procedure, automation-first testing |
| [Voice access, history of updates](https://support.microsoft.com/en-US/accessibility/windows/voice-access/history-of-voice-access-updates) | Microsoft Support, entries undated | 2026-10-31 | what the owner's voice tool can do: voice shortcuts, natural commanding, fluid dictation, wait time before acting |
| [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) | APG 1.2, W3C Note, November 2021 (its change history names no later version) | 2026-11-08 | patterns for web widgets: roles, states, keyboard support |
| [Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/) | Nielsen Norman Group, 2023-05-14 | 2026-11-22 | where a failure shows, its weight by severity, no colour alone, no blame, keeping the person's input |
| [10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) | Nielsen Norman Group, 1994, updated 2024-01-30 | 2026-11-22 | heuristic 5, prevent the failure first; heuristic 9, plain words, the problem, a way out |
| [Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/) | Nielsen Norman Group, 2006-12-03 | 2026-11-22 | detail behind a labelled control, two levels at most |
| [Error Messages, Windows](https://learn.microsoft.com/en-us/windows/win32/uxguide/mess-error) | Microsoft Learn, 2022-01-11 | 2026-11-22 | problem, cause, solution; one message per cause; an unknown cause said as unknown; show and hide details |
| [InfoBar](https://learn.microsoft.com/en-us/windows/apps/design/controls/infobar) | Microsoft Learn, 2025-02-25 | 2026-11-22 | a failure in place that stays until resolved; a dialog only when the app is blocked |
| [Error message, GOV.UK Design System](https://design-system.service.gov.uk/components/error-message/) | GOV.UK, January 2024 | 2026-11-22 | what went wrong and how to fix it, per cause, with no filler words |
| [Alerts, Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/alerts) | Apple, changes to 2024-02-02 | 2026-11-22 | alerts used sparingly, never at launch; the title says what happened |
| [Buttons, Windows apps](https://learn.microsoft.com/en-us/windows/apps/design/controls/buttons) | Microsoft Learn, 2026-10-14 | 2026-12-12 | a button's text is a verb; a button grows or wraps before its text overflows |
| [UI Copy](https://www.nngroup.com/articles/ui-copy/) | Nielsen Norman Group, 2019-03-03 | 2026-12-12 | a command leads with a verb; a label that changes names the state the tap leads to |
| [Toggle-Switch Guidelines](https://www.nngroup.com/articles/toggle-switch-guidelines/) | Nielsen Norman Group, 2018-07-29 | 2026-12-12 | the words for a state beside the control that changes it |
| [Proximity Principle in Visual Design](https://www.nngroup.com/articles/gestalt-proximity/) | Nielsen Norman Group, 2020-08-02 | 2026-12-12 | related things close together; a far-away item goes unseen |
| [Buttons, Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/buttons) | Apple, changes to 2025-12-16 | 2026-12-12 | a text label starts with a verb |
| [Toggles, Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/toggles) | Apple, changes to 2024-03-29 | 2026-12-12 | states that differ by more than a fill; space for the longest label |
| [Layout, Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/layout) | Apple, changes to 2026-09-09 | 2026-12-12 | related items in one group; two text buttons in a row at most on a phone |
| [Writing Style, GNOME Human Interface Guidelines](https://developer.gnome.org/hig/guidelines/writing-style.html) | GNOME, undated | 2026-12-12 | one control's text never finishes the sentence of another |
| [Button Pattern, ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/patterns/button/) | W3C, undated page of APG 1.2 | 2026-12-12 | a toggle keeps its label and tells its pressed state, or changes its label and tells none |

Apple's Human Interface Guidelines join the table when a project runs on an Apple platform.

## 6. Keeping up with what works

- **A survey every 90 days** (*proposal*): a dated doc in the project at hand,
  `docs/NN-interface-survey.md`, on what is new in voice and hands-free interfaces (the
  platform's own voice tools, on-device speech models, natural-language commanding, gesture and
  camera input), what of it would work for the owner, and what to try. It ends in questions for
  the owner, as every dated doc does (WORKING.md, section 3).
- **Measured, not assumed.** A claim that something works by voice points to its proof in the
  records, the same as any other claim (WORKING.md, section 6).

## 7. Before a change reaches the owner

1. Can the owner take every new action and change every new setting by voice? Which words?
2. Does anything need typing, a small click, a double-click, a hover, or a precise drag?
3. Does every new control have a short, sayable name that contains its visible label?
4. Does the platform hear the control's name, role, value, state, and events?
5. How does the owner hear what happened, from across the room?
6. Can a misheard command be undone by voice?
7. Is anything handed to the owner that is low level: a command, a file, a script, a path?
8. Are the platform's guidelines in section 5 checked within 90 days?
9. How was it tried by voice and with Narrator, and where is the record?
10. Does it pass Nielsen's ten heuristics, and is it free of every deceptive pattern in the
    catalogue?

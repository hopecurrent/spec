# Study, Dec 12, 2026: what the published guides say about a button's label, a state, and a label cut off

**Reader.** The owner, deciding whether three new `screen-` rules stand; a session that draws a
control. After reading, the reader knows what went wrong on one screen, which published guides
would have caught it, what each guide says in its own words, which rules the spec already had,
and what the session could not read.

**Status.** Applied the same day, in version 2026-12-12 (CHANGES.md). DESIGN.md, section 4, holds
the three rules. The owner asked for the search and for the rules in one request and has not yet
read either. Each rule applies now and waits for the owner's review.

## What the owner saw

The admin page of Jasper's Street Studio, on the owner's phone, Dec 12. Beside the gallery
picker stood a narrow column: a button "Stage" (or "Unstage"), a line of small text at the foot
of the column, and a button "JPEG M".

- The small text said "Stage to show it". The owner: it "is not a real sentence".
- The owner: "the button is Stage, that's a verb. use 'Staged' to denote the gallery that's
  staged, and put the information near the button".
- The screen cut off "JPEG L" and "JPEG M" at times. The column was 5.6 rem wide, and the label grew
  by one character while the camera changed size.
- The owner asked for the gallery picker at full width, with Stage and Size in a row over it,
  and for the Size button to show only the size.

The owner then asked a session to search for the published guidelines that would have caught
this and to add them to the spec.

## The sources, and what the session read of each

A session fetched each page on Dec 12, 2026. A quotation in DESIGN.md repeats the page's own
sentence as fetched that day.

| source | what the session read | what it says |
|---|---|---|
| [Buttons, Windows apps](https://learn.microsoft.com/en-us/windows/apps/design/controls/buttons), Microsoft Learn, updated 2026-10-14 | "Button text" and "Recommendations" | "Usually button text is a single word that is a verb." "Make sure the purpose and state of a button are clear to the user." For "Buttons with overflowing text": increase the width and wrap, or increase the height and wrap |
| [Command Buttons, Windows 7](https://learn.microsoft.com/en-us/windows/win32/uxguide/ctrl-command-buttons), Microsoft Learn, 2025-03-11 | "Labels" and "Guidelines" | "Start labels with an imperative verb and clearly describe the action that the button performs." "Don't use command buttons to set state." The page says that Microsoft has not updated it since Windows 7, so no rule cites it |
| [UI Copy](https://www.nngroup.com/articles/ui-copy/), Kaley, Nielsen Norman Group, 2019-03-03 | the whole page | "Lead with verbs or verb phrases that clearly outline what will happen after the command is selected." "Commands should always reflect the state the system will move into, rather than the current state." Standing labels such as Back, Next, and Settings need no verb |
| [Toggle-Switch Guidelines](https://www.nngroup.com/articles/toggle-switch-guidelines/), Kendrick, Nielsen Norman Group, 2018-07-29 | the whole page | "state descriptors — the words On and Off next to the toggle — can provide clear visibility of the system status." "Avoid asking questions and write for scannability." |
| [Proximity Principle in Visual Design](https://www.nngroup.com/articles/gestalt-proximity/), Harley, Nielsen Norman Group, 2020-08-02 | the whole page | "placing related elements close together" and "separating unrelated elements"; "far-away items can be easily overlooked by task-focused users" |
| [10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/), Nielsen, 1994, reviewed 2024-01-30 | heuristics 1, 2, 4, and 6 | "Communicate clearly to users what the system's state is"; "Users should not have to wonder whether different words, situations, or actions mean the same thing." |
| [Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/button/), W3C, ARIA Authoring Practices Guide | "About This Pattern" | "it is critical the label on a toggle does not change when its state changes." A label that changes ("Mute", then "Unmute") needs no `aria-pressed` |
| [Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/), W3C | 1.4.4, 1.4.10, 1.4.12, 2.4.6, 2.5.3, 2.5.8, 3.2.4, and 4.1.3, each with its failures | Failure F69 is resizing text that "causes the text, image or controls to be clipped, truncated or obscured". Failure F104 is "clipped or overlapped content when text spacing is adjusted". Under 4.1.3 a status message reaches assistive technology "without receiving focus" |
| [Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons), [Toggles](https://developer.apple.com/design/human-interface-guidelines/toggles), and [Layout](https://developer.apple.com/design/human-interface-guidelines/layout), Apple, Human Interface Guidelines, changes to 2025-12-16, 2024-03-29, and 2026-09-09 | each page's text, from the data file the page loads | "consider starting the label with a verb to help convey the button's action". "Avoid relying solely on different colors to communicate state". "Measure the space needed to accommodate the longest button label". "Group related items to clearly express related information or functions." On a phone: "display no more than three buttons that contain glyphs — or two buttons that contain text — in a row" |
| [Writing Style](https://developer.gnome.org/hig/guidelines/writing-style.html), GNOME Human Interface Guidelines, undated | the whole page | The text of one control never finishes the sentence of another; DESIGN.md quotes the rule. "A three-word label that provides clear information is better than a one-word label that is ambiguous or vague." |
| Material Design 3, "Buttons" | nothing: the page needs a script to show its text, and the session read no copy of it | no rule cites it |
| KDE Human Interface Guidelines, "Labels" | nothing: the address a search gave answered "not found" | no rule cites it. A search summary said that KDE also keeps a toggle's label unchanged; the session did not see the page |

## What the guides agree on

- **A button's label is a verb for what the tap does.** Microsoft, Nielsen Norman Group, and
  Apple each say so. "Stage" kept this. "JPEG M" did not: it named a format and a value.
- **A state shows where the control is.** The proximity principle and the toggle guidelines put
  the words for a state next to the control. The screen put "Stage to show it" at the foot of
  the column, under three other buttons, in the smallest text on the screen.
- **A label shows whole.** WCAG fails text that a control clips, and Microsoft and Apple size a
  button to its longest label.

## Where the guides differ

Nielsen Norman Group lets a command's label change with the state and name the state the tap
leads to. The ARIA Authoring Practices keep a toggle's label fixed when the control tells the
platform a pressed state. The two fit together, and `screen-button-label-is-a-verb` takes both:
a label that changes says no pressed state, and a label that stays says one. "Stage" and
"Unstage" are the first kind.

No guide the session read names the fault in "Stage to show it" as a fault of grammar. The
nearest are GNOME's rule against a sentence built from the text of two controls, since the
line borrowed the button's label as its verb, and the toggle guidelines' "write for
scannability". The rule's wording for it, that a screen says what is so and leaves out how to
use a control, is the session's, from the owner's words.

## What the spec already had

Four rules already covered part of this, and the screen did not keep them. The session found no
record that anyone checked the screen against them.

- `screen-content-first`: the gallery picker shared its width with a column of buttons.
- `screen-short-labels`: "JPEG M" where "M" names the thing.
- `screen-viewed-at-real-size-first`: a look at the phone's size shows a label cut off.
- `user-error-beside-its-source` puts a failure on the thing it concerns. No rule said the same
  of a state.

## The three rules

- `screen-button-label-is-a-verb`
- `screen-state-word-beside-its-control`
- `screen-no-label-cut-off`, which a program can check: a browser test at the screen's real size
  fails a control whose content is wider or taller than its box.

## The rules tried on a model

`doc-rule-form-do-x-because-y` asks a session to try a new rule on the model in use. On Dec 12 a
session gave a second model, with no other context, the three rules and the old screen's markup
and styles, and asked which rules the screen broke. The styles in that trial said that a button
hides what overflows it; the session wrote that line from the owner's report and did not copy it
from the page.

- It found all three faults the owner found. They are the instruction in the hint, the hint
  with no state word, and a column whose width nothing ties to its labels.
- It found one more. The hint changes while the owner looks and told the platform nothing.
- It found one the owner did not name: "Code", on the page from the Pi, is a noun.
- It asked whether an ellipsis that marks a wait counts as a cut, and what the narrowest screen
  is. The rule now answers both.

## What the rules leave out

- Capital letters in a label. Microsoft's older guide asks for sentence style and GNOME for
  header style; the spec has no rule, and the owner has not asked for one.
- How many buttons a row holds. Apple gives two text buttons on a phone. The new row on the
  admin page holds two from the tablet and four from the Pi.
- A check for the first two rules. A program cannot tell a verb from a state word in every
  language; review holds them.

## Questions for the owner

1. Do the three rules stand as written?
2. "Code", the button on the page from the Pi that shows a gallery's code, is a noun, and
   `screen-button-label-is-a-verb` asks for a verb. The words are the owner's to choose: "Show
   code", or keep "Code"?
3. The admin page runs in the browser of the owner's phone. The session added Apple's pages to
   the table of guidelines without knowing whether the phone is Apple's. Keep the rows, or
   remove them?

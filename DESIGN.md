# How to build a system

*Part of the spec; README.md names the version. First written in Jasper's Street Studio
(`DESIGN.md`; `docs/03`, `docs/25`, `docs/28`) and Hennri (`DECISIONS.md`, 2026-10-27, the
boundary decision; `docs/04`, 2026-11-03, dependency inversion throughout). the owner, Oct 27: "Ensure every
part of the system has a design pattern behind it that matches one a real engineer would use."*

## 1. Principles

Written for whoever maintains a system next, be it human or not. The rules are what keep it small.

1. **Depend on contracts, not on parts.** Every part talks to the others through a written
   contract (PROTOCOLS.md). Swap a part, keep the contract, nothing else moves. (Dependency
   inversion.)
3. **One writer for every piece of shared state.** Every contract file, every state file, every
   table has exactly one part that writes it; the rest read. A write is atomic: write a
   temporary file, flush it, sync it, check that close succeeded, then rename it into place, so
   a reader never sees half of anything and a pulled plug leaves the old file or the new one.
4. **Fail visible, recover by restart.** Every fault ends up where the owner looks (a red dot,
   a line in a status view), and every recovery is a restart the owner can trigger in one step.
   No hidden retries that outlast a minute.
5. **The project's constraints beat engineering taste.** A cleaner design that needs more
   parts loses.
6. **Enterprise-grade engineering, non-corporate implementation.** Contracts, supervisors,
   tests, written rules; and no accounts, no vendor lock-in, no licence server, nothing that
   phones home.
7. **Only documented protocols.** Only what the makers support on purpose and document. No
   imitations of a vendor's private protocol: they break when the vendor moves and they are
   nobody's contract.
8. **Every name in one file.** Names, addresses, hosts and ports live in one place a test can
   check; a script or page that carries one by hand fails the build.
9. **Change one thing, prove it, then the next.**
10. **Don't reach into another part's internals to fix a symptom.** Fix the part, or restart it.
11. **Crossing a boundary** (between languages, processes or machines; the owner, Oct 27): "Async,
    large payloads, no calls going deep into the stack, ever." PROTOCOLS.md, section 2, says
    what that means for a protocol.

## 2. Every part names its pattern

**design-named-pattern-per-part.** Every part follows a pattern a working engineer would name, from a standard
source. No vibe code: a session that cannot name the pattern stops and finds it. *Why:* a part
with no named pattern has no second reader who knows how it should work. *Source:* the owner,
Oct 27 ("Ensure every part of the system has a design pattern behind it that matches one a real
engineer would use"). *Checked by:* `design-pattern-table`.

**design-pattern-table.** A project's `DESIGN.md` has a table of every part: part, pattern, source,
and *departs*, where the code is not yet what the pattern asks, said plainly. A new part comes
with its row; a test fails a code file that has none. The same doc lists the project's
boundaries (`design-ports-table`). *Why:* the table is the one place a reader learns the design, and
the test keeps it true. *Source:* the owner, Oct 27; Hennri, `docs/03`. *Checked by:* the template, which creates the table; the
project's standards test (Beep Do's `tests/test_standards.py` is the shape). *Not yet checked*
in every repo.

## 3. The patterns in use

The patterns the two projects already use, and the job each does in them. A new part should
reach for one of these first; a pattern not here is fine with its source named.

| pattern | use it for | source |
|---|---|---|
| Ports and adapters | a boundary to hardware, a vendor's API or a service: the port is what the core needs and nothing more | Cockburn |
| Adapter | wrapping a vendor's API, or a tool run as a program, behind a port | GoF |
| Fake | a working stand-in at a boundary (a camera made of files, a bucket made of a Map), so tests run anywhere; it logs every request it gets | Meszaros |
| Contract test | one suite that every implementation of a port passes, the fake included (WORKING.md, test-contract-suite-every-implementation) | *Software Engineering at Google*, ch. 13 |
| Test Data Builder | test data from a builder with defaults and overrides (WORKING.md, test-data-builder) | Meszaros |
| Constructor injection, Pure DI | a part takes what it needs as parameters and only assigns them; no container, the compiler checks the graph | Seemann |
| Volatile and stable dependencies | a seam only for what needs a runtime set up, is not there yet, or answers differently on a different day; none for a value, a pure function or the standard library (section 5) | Seemann |
| Composition Root | the one place that makes and wires the parts; `main` imports the parts and starts them | Seemann |
| Supervisor | a process that restarts a confused one, with a watchdog (silent too long means replaced) and restart backoff | OTP |
| Single Writer | one owner of each file or piece of state, under one lock | Thompson |
| Producer-Consumer | one queue and one worker, not a thread per item | POSA |
| Observer | waiting for a change instead of asking again and again (runtime-events-over-polling) | GoF |
| Command, Command table | actions as a table of functions, one each, that a test can walk; the touches or the requests become commands | GoF |
| Strategy | choosing between interchangeable ways, each turn | GoF |
| Front Controller, Route table | one handler takes every request and looks the path up in a table; never an if-chain of routes | PoEAA |
| Template View | a page with placeholders the server fills in | PoEAA |
| Gateway | the one module that talks to an outside API; one request in flight (runtime-one-request-in-flight) | PoEAA |
| Model, View-model, Views | a page or UI in parts. The model is plain data and rules: no page, no clock, no network. The view-model holds what the screen shows and what each tap may do now, one object replaced whole, driven by a clock passed in. The views draw it and call its commands; nothing else changes what the screen shows. | Gossman, MVVM |
| Poller | asking again only after an answer, backing off while nothing answers, silent while the screen is off | Brooker |
| Timeout | every call over a network: a stated longest wait, after which the caller goes on without the answer | Nygard |
| Circuit Breaker | a call that keeps failing stops being made for a stated time, then one call tries again (section 3, design-timeout-circuit-breaker-idempotency-key) | Nygard |
| Idempotency Key | an action that must not happen twice: the caller sends a key with it, and the far side answers a repeat with the first result | Leach |
| Reconciliation loop | on a timer and on an event, compare what is with what should be and put it right | Kubernetes controller |
| Mirror | work out what the far side should hold from the near side's files each turn, and send the difference | rsync |
| Idempotent provisioning, build, deploy | desired state; safe to run again | |
| Transaction Script | one administrative change, applied everywhere it lives | PoEAA |
| Settings schema with defaults | read-only defaults beside the code, the chosen values in the data; one writer | 12-factor app, III |
| Single source of truth, message catalog | names in one file; every string a person reads in one catalog | 12-factor app, III |
| Pure function | text in, picture out; a seed in, places out | |
| Functional core, imperative shell (sans-IO) | the part that decides is pure, and its tests call it as a function; a thin shell feeds it and takes its output | Bernhardt; the sans-IO protocol libraries |
| Humble Object | the part a unit test cannot reach (a GPU, a screen) stays as thin as possible, and every decision moves out of it | Meszaros; Fowler |
| Published Language | the shapes that cross a boundary, in one file both sides read (section 5, design-shared-schema-in-one-file) | Evans |
| Append-only log | test records: never written by hand, never changed | JUnit XML |
| Doc checked by a test | a document that lists parts, rules or names, and a test that walks both the document and the code and fails on a difference: this spec's rule list, a pattern table, a names file, a threat model | this org (Hennri, `docs/03`) |
| Resource accounting | counts of everything made and let go, so a test can show nothing grows | Nygard, "Steady State" |
| Capability link | a secret in the address is the credential (a key in the fragment, which the browser never sends) | |
| A step at an address | each step of a flow at its own address, so Back and reload work; a step is a page or a view, never a popup only a script knows about (the owner, Oct 30: "each button/link being a page, not some js popup; or at least views in mvc") | PoEAA, Front Controller |

**Sources.** GoF = Gamma et al., *Design Patterns* (1994). PoEAA = Fowler, *Patterns of
Enterprise Application Architecture* (2002). POSA = Buschmann et al., *Pattern-Oriented
Software Architecture* (1996, 2000). Nygard = *Release It!* (second edition, 2018). Cockburn =
"Hexagonal Architecture" (2005). Seemann = *Dependency Injection* (2011). OTP = Erlang/OTP
design principles. Meszaros = *xUnit Test Patterns* (2007). Thompson = "Single Writer
Principle" (2011). Brooker = "Exponential Backoff and Jitter", AWS Architecture Blog (2015).
Gossman = the MVVM pattern (2005). 12-factor = the Twelve-Factor App. Bernhardt = "Functional
Core, Imperative Shell" (2012). Evans = *Domain-Driven Design* (2003). Fowler =
martinfowler.com, "Humble Object". *Software Engineering at Google* = Winters, Manshreck,
Wright (2020). Hevery = Wolter, Ruffer, Hevery, *Guide: Writing Testable Code* (Google, 2008).
Lieberherr = the Law of Demeter (1988). Martin = *Agile Software Development* (2002), the
dependency inversion principle. Leach = "Implementing Stripe-like Idempotency Keys in
Postgres" (2017).

**design-timeout-circuit-breaker-idempotency-key.** Every call over a network from a device that may be on a weak link has
a Timeout and a Circuit Breaker, and every action that must not happen twice after a lost reply
carries an Idempotency Key. *Why:* the catalogue had backoff and one request in flight, and not
the three the field reaches for first on a phone. *Source:* Nygard; Leach; the owner, Nov 21.
*Checked by:* the project's pattern table names the pattern for each such part
(`design-pattern-table`). *Not yet checked.*

## 4. Anything a person sees or touches

From Jasper's Street Studio (`docs/03`, `docs/04`, `docs/25`), with the act taken out. Review
checks a screen, a question, or a page against these before it ships. Ids `user-` for anyone a
program serves, `screen-` for how a screen looks; how the owner uses a program is INTERFACE.md.

**user-review-against-four-principles.** Review checks anything a person uses against four principles.
*Self-determination*: the program invites the person, never pushes; nothing picks for them.
*Independence*: nothing to install, no account, no name asked, nothing that needs a service they
did not choose. *Consent*: what the program says to the person is what happens, in full, in
every language the page speaks, and the same in each; "on the screen here" is not consent to "on
the web for good". *Reducing suffering*: the person who most needs the easy exit gets it; a way
back exists for anything they can regret. *Why:* these are what the project is for. *Source:*
Jasper's Street Studio, `docs/25`. *Checked by:* review before a screen ships. *Not yet
checked.*

**user-no-social-proof-nudges.** No order, size, highlight, pre-selection, pre-check, or suggestion comes from
what other people chose. Order by time; equal sizes. No counts, no "most popular", no "be
the first", no filler when something is empty: an empty list is empty and says so in one line.
No autocomplete, suggested words, or recommendations. *Why:* self-determination. *Source:*
Jasper's Street Studio, `docs/25`. *Checked by:* review. *Not yet checked.*

**user-screen-stable-and-predictable.** Nothing hides and then appears, nothing animates in, nothing changes because
someone lingered or came back; the same screen looks the same every time. Motion follows the
platform's reduced-motion setting (INTERFACE.md, `accessibility-follows-system-settings`) and nothing
moves for its own sake. No gags. *Why:* a surprise is a push. *Source:* Jasper's Street Studio,
`docs/25`; the owner, Nov 8 (reduced motion: "Just follow the platform settings"). *Checked by:*
review. *Not yet checked.*

**user-free-to-leave.** Walking away mid-way is a normal exit: no prompt, no penalty, no record. No
"are you sure?". *Why:* reducing suffering. *Source:* Jasper's Street Studio, `docs/25`.
*Checked by:* review. *Not yet checked.*

**user-fewer-words.** Before adding a string, try a picture, a number, a mark, or nothing. Before
keeping one, try removing it. Removing a string is always allowed. Every string a person reads
lives in one message catalog, in every language the project supports, at equal size; nothing in
one language only. *Why:* someone who did not come for it reads every word. *Source:*
Jasper's Street Studio, `docs/03`. *Checked by:* the catalog test. *Not yet checked.*

**user-one-tap-controls.** Every control a person touches is one tap. No menus or settings for the person.
*Why:* independence. *Source:* Jasper's Street Studio, `docs/03`. *Checked by:* review. *Not yet
checked.*

**user-copy-is-owners-words.** The copy is the owner's exact words. No added adjectives, no metaphors, no marketing
voice. *Why:* WORKING.md, `doc-restates-owner-in-standard-terms`. *Source:* Jasper's Street Studio. *Checked by:*
review. *Not yet checked.*

**user-no-identifying-data-kept.** A program keeps nothing that tells one person or one device from another:
no name, MAC address, IP address, device name, user agent, or per-person counter in any file or
log.
Counts (numbers per day, telling no one from another) are fine and stay on the owner's machines.
No analytics, no telemetry, no crash reporting that leaves the box. Logs exist to fix the
system, not to study people, and hold no identity. Personal data never goes in a URL's query
string. *Why:* consent and independence. *Source:* Jasper's Street Studio, `docs/04`. *Checked
by:* a check of logs and records for addresses (WORKING.md, `test-reports-name-device-by-role`). *Not yet
checked.*

### Telling a person what went wrong

Started 2026-11-22 at the owner's word, after a card in greenthread failed and showed no reason,
and an alert hid the reason it had: the questions about what an alert shows are low level, so
the org takes the field's guidance as a draft and keeps the draft here. A session read each source on
2026-11-22 (INTERFACE.md, section 5). The owner kept the twelve rules drawn from the field on
2026-11-22 and added the thirteenth.

**user-error-says-what-why-and-next.** Tell a person what happened, why, and what happens next
or what to do, in plain words. Say that the cause is unknown when the program does not know it.
*Why:* a message a person cannot act on is noise, and a guessed cause sends them the wrong way.
*Source:* Nielsen, heuristic 9; Microsoft, "Error Messages" (problem, cause, solution; an
unknown cause is said as unknown); GOV.UK Design System, "Error message"; kept by the owner, Nov 22, 2026. *Checked by:* review. *Not yet checked.*

**user-error-one-message-per-cause.** Give each cause the program can tell apart its own
message. *Why:* one message for five causes leaves the person to find out which. *Source:*
Microsoft, "Error Messages"; GOV.UK Design System, "Error message"; kept by the owner, Nov 22, 2026.
*Checked by:* review. *Not yet checked.*

**user-error-in-text-not-colour-alone.** Say a failure in text. Colour and an icon may mark it,
and never carry it alone. *Why:* some people cannot see the colour, and a screen reader reads
words. *Source:* WCAG 1.4.1 and 3.3.1; Nielsen Norman Group, "Error-Message Guidelines"; kept by the owner, Nov 22, 2026. *Checked by:* a test that reads the accessibility tree
(`accessibility-name-role-value`). *Not yet checked.*

**user-error-beside-its-source.** Show a failure on the thing it concerns: the card, the field,
the row. A failure with no such thing goes in one region of the screen kept for failures.
*Why:* a person has to connect the message to what it is about. *Source:* Nielsen Norman Group,
"Error-Message Guidelines"; GOV.UK Design System, "Error summary"; kept by the owner, Nov 22, 2026.
*Checked by:* review. *Not yet checked.*

**user-error-interrupts-only-when-blocked.** Show a failure in place and let the person go on.
Stop the person with a dialog only when nothing else can be done until they answer. *Why:* an
interruption costs every time, and most failures leave other work open. *Source:* Nielsen
Norman Group, "Error-Message Guidelines" (the weight follows the severity); Microsoft,
"InfoBar" and "Dialogs"; kept by the owner, Nov 22, 2026. *Checked by:* review. *Not yet checked.*

**user-error-announced-without-moving-focus.** Put a failure in a region the platform announces
(on the web, `role="alert"`; `role="status"` for progress), which is in the page before the
message arrives, and leave the focus where it was. *Why:* a moved focus loses the person's
place, and a region added with its message is not announced. *Source:* WCAG 4.1.3; the ARIA
Authoring Practices Guide, the alert pattern; W3C technique ARIA19; kept by the owner, Nov 22, 2026.
*Checked by:* a test that reads the accessibility tree (`accessibility-name-role-value`).
*Not yet checked.*

**user-error-stays-until-resolved.** Keep a failure in view until it is resolved or the person
sends it away. Nothing about a failure disappears on a timer. *Why:* a timed message is missed
by anyone who was not looking, and speech takes the time it takes
(INTERFACE.md, `accessibility-no-time-limits`). *Source:* the ARIA Authoring Practices Guide,
the alert pattern; Microsoft, "InfoBar"; kept by the owner, Nov 22, 2026. *Checked by:* review.
*Not yet checked.*

**user-error-no-blame-no-filler.** Say a failure without blame and without filler: no "invalid",
no "oops", no "please", no apology for a small thing, no joke. *Why:* the words that are left
are the ones a person needs (`user-fewer-words`). *Source:* GOV.UK Design System, "Error
message"; Nielsen Norman Group, "Error-Message Guidelines"; Microsoft, "Error Messages"; kept by the owner, Nov 22, 2026. *Checked by:* review. *Not yet checked.*

**user-error-repaired-before-reported.** Repair or try again before reporting, and prevent the
failure where the program can. A failure the program recovered from stays where a person can
look for it, and interrupts no one. *Why:* preventing a problem beats a good message, and a
message nobody can act on trains a person to ignore the next one. *Source:* Nielsen, heuristic
5; Microsoft, "Error Messages"; kept by the owner, Nov 22, 2026. *Checked by:* review.
*Not yet checked.*

**user-error-detail-behind-one-disclosure.** Put the system's own message, a code, and the last
lines of a log behind one labelled control, closed at first, which the person opens. The control
tells the platform whether it is open (on the web, `details`, or a button with
`aria-expanded`). The plain words stay in front, and nothing is hidden a second level down.
*Why:* the reason is then one step away for whoever wants it and in nobody's way. The person
opens it by their own act, so `user-screen-stable-and-predictable` holds. *Source:* Microsoft,
"Error Messages" (show and hide details); Nielsen, "Progressive Disclosure" (two levels at
most); the ARIA Authoring Practices Guide, the disclosure pattern; kept by the owner, Nov 22, 2026.
*Checked by:* review. *Not yet checked.*

**user-error-unique-code-and-translated-message.** Give every error a code of its own, and
write its message in every language the program speaks. A code names one cause and keeps that
meaning for good. The message comes from the program's catalog by its code, and the code shows
behind the disclosure (`user-error-detail-behind-one-disclosure`), beside the words and in
place of none. *Why:* a code reads the same in every language, so a person, a log, and a search
can each name the failure, and a message in one language alone leaves every other reader with
nothing. *Source:* the owner, Nov 22, 2026 ("all errors use a unique error code, and the message
must have translations in all languages"); Microsoft, "Error Messages" (a unique code for each
cause, behind the details). *Checked by:* a test that every code has a message in every catalog
the program ships. *Not yet checked.*

**user-error-keeps-the-persons-work.** Keep what the person wrote and chose when something
fails. *Why:* losing work to a failure makes the person pay for it twice. *Source:* Nielsen
Norman Group, "Error-Message Guidelines"; GOV.UK Design System, "Error message"; kept by the owner, Nov 22, 2026. *Checked by:* review. *Not yet checked.*

**user-error-at-start-shown-in-the-window.** A program that cannot start opens its window and
says so there, with the reason, and keeps trying. It shows neither an alert at launch nor an
empty window. *Why:* an empty window says nothing, and an alert at launch stops a person before
they have asked for anything. *Source:* Apple, Human Interface Guidelines, "Alerts" (no alert at
launch; show a label in place); Microsoft, "InfoBar", by analogy; the support in the field is
thin, and no source the session read covers a shell whose background program fails; kept by the owner, Nov 22, 2026. *Checked by:* review. *Not yet checked.*

**Voice first, and the platform's accessibility as the contract.** How the owner uses a program
(by voice and broad strokes, never typing or small clicks), and what every program owes the
platform's assistive technology, is INTERFACE.md; `accessibility-no-commands-or-files-for-owner` says that nothing low level
is ever handed to the owner.

### The V- rules for how a screen looks

Started 2026-11-07 at the owner's word, of a Kindle home screen whose title said "House" right
after the owner tapped "House": "I just clicked house. I don't need to know anything about
house. It's just taking up space." And: "start putting together a set of design guidelines. They
have to be checked whenever any visual interface is being done." On a desk, the setup repo's
hook `hooks/design_rules.py` puts these ids in front of the session before each edit to a file
that draws a screen and before the session publishes each artifact; in the cloud the same hook
runs from the session's settings. Before a screen reaches the owner, the session looks at it at
the real screen's size (`screen-viewed-at-real-size-first`) and names, in its report, any rule it did not keep and why.
The session read the sources on 2026-11-07, and the one marked "not verified" only in a
secondary source.

**screen-no-echo-of-choice.** No text repeats what the owner just chose. A screen opened by tapping "House"
does not say "House". *Why:* every extra unit of information lowers the visibility of the ones
that matter. *Source:* Nielsen, "Aesthetic and minimalist design", 1994; the owner, Nov 7.
*Checked by:* the hook shows the rule; review. *Not yet checked.*

**screen-every-element-serves-purpose.** Every element serves what the owner came to the screen for, now. What is
rarely needed goes behind a tap, or goes. *Why:* Nielsen's eighth heuristic. *Source:* Nielsen,
1994. *Checked by:* review. *Not yet checked.*

**screen-each-fact-once.** Each fact appears once on a screen. *Why:* ink that carries no information
comes out. *Source:* Tufte, the data-ink ratio, 1983 (read in a summary; not verified).
*Checked by:* review. *Not yet checked.*

**screen-no-redundant-labels.** A screen leaves out a label that only says what the content plainly is
("Weather" on top of a temperature and a sky), unless the content would be unclear without it.
*Why:* Tufte; SAP Fiori leaves the top bar's title empty "to avoid redundant titles". *Source:*
Tufte, 1983; SAP Fiori for Android. *Checked by:* review. *Not yet checked.*

**screen-short-labels.** A label is as short as it can be while still naming the thing. The label
also stays the control's spoken name (INTERFACE.md, `accessibility-label-in-name`). *Why:* "Omit
needless words". *Source:* Strunk, 1918; Krug, 2000 (not verified). *Checked by:* review. *Not
yet checked.*

**screen-button-label-is-a-verb.** A button's label is the verb for what a tap does: "Stage", "Save", "Restart link".
A button that does a thing and undoes it takes the verb for what the next tap does ("Stage", then
"Unstage") and tells the platform no pressed state; or it keeps one label and tells the platform
its pressed state. A word for a state ("Staged", "On") is text beside the button
(`screen-state-word-beside-its-control`), never the button's label. Two kinds of control take no
verb: a label the field already reads as a command ("Back", "Next", "Settings"), and a control
that steps through values, which shows the value's name and the value it holds now ("Size M").
*Why:* a person reads a button's label as what happens next, and a label that could be a state
or an action makes the person guess which. *Source:* Microsoft, "Buttons" ("Usually button text
is a single word that is a verb"); Nielsen Norman Group, "UI Copy", 2019 ("Lead with verbs or
verb phrases that clearly outline what will happen after the command is selected"; "Commands
should always reflect the state the system will move into, rather than the current state");
Apple, "Buttons" ("consider starting the label with a verb to help convey the button's
action"); W3C, ARIA Authoring Practices, the Button pattern ("it is critical the label on a
toggle does not change when its state changes"); the owner, Dec 12 ("the button is Stage, that's
a verb"); [docs/17](docs/17-labels-actions-and-states.md). *Checked by:* review. *Not yet
checked.*

**screen-state-word-beside-its-control.** A state shows in the word for the state ("Staged", "Connected", "Off"),
beside the control that changes it. The word is a past participle or an adjective. The text on a screen says
what is so and leaves out how to use a control, because the control's label already says what a
tap does. A state that changes while the owner looks is a status message to the platform (WCAG
4.1.3). *Bad:* "Stage to show it" at the foot of a column, under three other buttons. *Good:*
"Staged" next to the Stage button. *Why:* things placed close together read as one group, and
"far-away items can be easily overlooked by task-focused users"; a state written as an
instruction reads as neither a state nor a sentence. *Source:* Nielsen Norman Group, "Proximity
Principle in Visual Design", 2020; Nielsen Norman Group, "Toggle-Switch Guidelines", 2018
("state descriptors — the words On and Off next to the toggle — can provide clear visibility of
the system status"); Nielsen's first heuristic, 1994; Apple, "Layout" ("Group related items to
clearly express related information or functions"); GNOME, "Writing Style" ("Avoid constructing
sentences from text in several controls"); the owner, Dec 12 ("use 'Staged' to denote the
gallery that's staged, and put the information near the button"). *Checked by:* review. *Not yet
checked.*

**screen-no-label-cut-off.** Every label shows whole. A control never clips or truncates the label it shows, and
an ellipsis in place of the missing part is a cut too. This holds at the narrowest screen the project supports (320 CSS
pixels wide where the project names none, WCAG 1.4.10's width), at 200 percent text, and for the
longest text the control ever shows. The label a control shows while it waits counts, and so
does the mark that says it waits. A control is at least as wide as its longest label. In a row too narrow for that, the label gets
shorter (`screen-short-labels`) or the row gives the control its space. *Why:* a label cut off
reads as another word or as none, and the name the owner says to click a control is its whole
label (INTERFACE.md, `accessibility-label-in-name`). *Source:* WCAG 2.2, 1.4.4 with its failure
F69 ("causes the text, image or controls to be clipped, truncated or obscured"), 1.4.10, and
1.4.12 with its failure F104; Microsoft, "Buttons" (for "Buttons with overflowing text":
"Increase button width, stack buttons, and wrap", or "Increase button height, and wrap text");
Apple, "Toggles" ("Measure the space needed to accommodate the longest button label"); the
owner, Dec 12 (a size button that cut off its own label at times). *Checked by:* a test that opens
the screen at its real size in a browser and fails a control whose content is wider or taller
than its box; Jasper's Street Studio, `tests/test_control.py`, is the first.

**screen-dashboard-fits-one-screen.** A home screen or a dashboard fits on one screen: no scrolling and no pages.
The screen leaves out what does not fit, and a short note says how much. *Why:* a dashboard is
"arranged on a single screen so the information can be monitored at a glance". *Source:* Few,
"Dashboard Confusion", 2004; the owner, Nov 7 ("I don't want them to do any kind of pagination
in the app"). *Checked by:* `screen-viewed-at-real-size-first` at the real size. *Not yet checked.*

**screen-glanceable-tiles.** A tile shows a value and one or two words, so it reads at a glance. *Why:* glancing
is reading text "often just 1 or 2 words long". *Source:* Laubheimer, Nielsen Norman Group,
2017. *Checked by:* review. *Not yet checked.*

**screen-content-first.** The owner's content takes the space; bars, frames, and decoration take as
little as they can. *Why:* "Less, but better"; the interface defers to the content. *Source:*
Rams, ten principles; Apple's Human Interface Guidelines (not verified). *Checked by:* review.
*Not yet checked.*

**screen-reduced-motion.** Motion follows the platform's reduced-motion setting (INTERFACE.md,
`accessibility-follows-system-settings`), and nothing moves for its own sake. On e-ink, no animation
and no smooth scrolling, and high contrast. *Why:* e-ink cannot show motion; elsewhere the
owner's setting decides. *Source:* Schmidtke, "How to Design for E-Ink Devices", 2023; the
owner, Nov 8 ("Just follow the platform settings"). *Checked by:* review. *Not yet checked.*

**screen-viewed-at-real-size-first.** The session looks at every screen at its real size before the owner sees it: on the
device, in an emulator, or in a screenshot. The report names a screen the session did not see as
not seen. *Why:* a screen no one looked at can be wrong in ways no test finds; the look itself is
the check. *Source:*
the owner, Nov 7 ("there's probably no way for you to check things"). *Checked by:* the report names
the screens seen. *Not yet checked.*

## 5. Dependency inversion throughout

The owner, Nov 3: "a complete reliance on dependency inversion throughout the code base ...
wise, not just like neurotic ... what ensures that there's an extreme amount of normalization
going on, such that it's very difficult for any kind of code duplication to happen. And it's
very difficult for any type of unit testing to test more than just the function calls." And
Nov 4: "into the spec for every repo. Every repo has a common dependency on these rules."
Principle 1 names it; this section is what makes it throughout and checkable. First written
in Hennri (`docs/04`).

**Wise, not neurotic** is Seemann's line: a seam goes only where a dependency is *volatile*, and
never where the dependency is *stable*. The test, in one line: *does using it need something set
up at runtime, or give a different answer on a different day?* If no, the thing is a value or a
function; call it. Google's Rust guide says the same from the other side (`rs-traits`): a trait
only for generic code, `impl` or `dyn Trait`, or an extension. A port, then, is a trait, a
`Protocol`, or an interface because a second implementation exists or is coming (a fake, the GPU
beside the CPU), never for its own sake. The cost of the indirection is not the reason to keep
seams out of the stable parts; the reason is that every seam is a place a reader has to look
twice.

| a seam here (volatile) | no seam here (stable) |
|---|---|
| I/O: a file read or written, a socket, a device | value types |
| the clock, random | pure functions over data: a parser, a phase, a compiler |
| a process or a thread; another program; a model server | the standard library |
| a vendor's API; the GPU | a part that never has a second implementation |
| another part's state | a part's own fields |

**The rules**, ids `design-`, written as README.md, "How a rule is written", asks. The checks are
structural tests over the code, the shape "doc checked by a test" takes (section 3).

**design-port-for-volatile-dependency.** A part reaches anything volatile (I/O, a file, the clock, random, a
device, the GPU, a process, a vendor, another part's state) only through a port handed to it.
*Why:* a test can run the part with a fake, and the volatile thing can change without the part
moving. *Source:* Seemann, volatile dependencies; principle 1. *Checked by:* a structural test with
a per-project list of the volatile calls (`std::fs::`, `Instant::now`, `thread::spawn`,
`open(`, `subprocess`, `socket`, `time.time`) that fails any file outside the adapters and the
root that makes one. *Not yet checked.*

**design-no-port-for-stable-dependency.** No port for a value type, a pure function, or the standard library. A
trait, `Protocol` or interface with one implementation and no fake is a finding. *Why:* the
"wise, not neurotic" line; `rs-traits`. *Source:* Seemann, stable dependencies; Google Rust
guide, "Traits". *Checked by:* a structural test that counts implementations per trait in the
code and its tests, and flags one with a single implementation. *Not yet checked.*

**design-one-composition-root.** One Composition Root per program. Nothing but the root (and a test) constructs a
part that has ports. *Why:* a part made in two places is the first duplication, and the graph is
readable in one file. *Source:* Seemann. *Checked by:* a structural test: only the program's
entry points and `tests/` call the constructors of the parts in the ports table. *Not yet
checked.*

**design-constructor-injection-only.** A constructor takes what it needs and assigns it. No
collaborator made, no file opened, no connection made, no control flow. *Why:* a unit test can
build the part with fakes and nothing happens until a call starts it (Hevery, flaw 1,
"constructor does real work"). *Source:* Wolter, Ruffer, Hevery. *Checked by:* a structural test
over `fn new` and `__init__` for the volatile list in `design-port-for-volatile-dependency` and for constructor
calls of other parts in the ports table. *Not yet checked.*

**design-law-of-demeter.** A part uses what its caller hands it, not what that reaches. Objects passed in
only to get at other objects, and names like `context`, `environment` and `manager`, are the
signs. *Why:* a test of the part would otherwise need the whole chain real (Hevery, flaw 2,
"digging into collaborators"). *Source:* Lieberherr, the Law of Demeter; Hevery. *Checked by:*
review, with the signs named; a structural check for chained calls on parameters is possible and
coarse. *Not yet checked.*

**design-fake-and-contract-test-per-port.** Every port has a fake beside it, owned with it, that logs every request
it gets; the fake and every real adapter pass one contract test (WORKING.md,
test-contract-suite-every-implementation). *Why:* the fake is how a unit test stays a unit test, and the contract
test is how the fake stays true. *Source:* Meszaros; *Software Engineering at Google*, ch. 13
("Fakes Should Be Tested", "The Fidelity of Fakes"). *Checked by:* a structural test: for each
port in the table, a fake exists and a test names both the fake and an adapter. *Not yet
checked.*

**design-unit-test-imports-one-unit.** A unit test imports the unit, the fakes of its ports, and the standard
library; nothing else. A test that imports two parts is an integration test and says so in its name
and its folder. *Why:* a unit test that can reach only the unit and its fakes tests that unit alone,
and fails only for a fault in that unit. *Source:* Meszaros; *Software Engineering at Google*, ch.
12; the owner ("very difficult for any type of unit testing to test more than just the function
calls"). *Checked by:* import-linter in Python (a `forbidden` contract per test module); in Rust a
test that reads the `use` lines of each file in `tests/` against the ports table. *Not yet checked.*

**design-no-duplicate-code.** No duplicated block over a stated size anywhere in the tree, across languages. The
lint script runs a clone detector with a threshold and fails over it. *Why:* the structure should
make duplicated code hard to write, and this check finds what no design foresaw. *Source:* the
owner, Nov 3 ("very difficult for any kind of code duplication to happen"). *Checked by:* a tool,
open: jscpd reads Rust, Python, TypeScript and shell in one run, has a threshold and an exit code,
and writes PMD-CPD XML; what the first run finds sets the threshold. *Not yet checked.*

**design-shared-schema-in-one-file.** The shapes that cross a boundary live in one file that both sides read.
*Why:* two copies of a shape drift, and the drift shows only at runtime. *Source:* Evans, Published Language; Jasper's `server/types.ts`. *Checked by:* review; in Rust the
crate's public types are that file. *Not yet checked.*

**design-ports-table.** The project's `DESIGN.md` lists every port, who depends on it, the adapters
that plug in today with the fake among them, and the reason for the port's shape: a generic or a
trait object, decided per port, with the reason docked beside it and looked at again when the
port changes (the owner, Nov 4: "per port ... it needs to be reasoned out, and the important
part is that as things change, we know that we should look at that reason again"). A part with
ports and no row fails a test. *Why:* the reason for a port's shape gets lost unless the session
writes it beside the port. *Source:* section 2, made specific; Seemann. *Checked by:* the template, which creates the table; the
project's standards test (Beep Do's `tests/test_standards.py` is the shape), with a ports
section. *Not yet checked.*

## 6. What not to do

- Do not add a part without its row in the project's pattern table.
- Do not make a part that has ports anywhere but the root, and do not reach a file, the clock,
  a device or a process from inside a part (section 5).
- Do not add a trait, `Protocol` or interface with one implementation and no fake.
- Do not add a second writer for any contract or state file.
- Do not let one side of a boundary import or shell out to what is behind the other side.
- Do not reach into another part's internals to fix a symptom.
- Do not retry on a fixed clock for ever, ask again before the last answer came, or knock on
  anything that is not the system's own (a scan of a network, a question to every device).
  CODE-STANDARDS.md has the rules (runtime-exponential-backoff, runtime-one-request-in-flight, runtime-talks-only-to-own-systems).
- Do not put a feature in front of a person without saying what it adds for them.
- Do not build on a vendor's private protocol.

## 7. What a design doc holds besides its parts

A project's `DESIGN.md` is in arc42's sections (WORKING.md, `doc-explainer-and-arc42`), and a change to a
design answers arc42's questions (`doc-arc42-questions-before-design-change`). These rules say what three of those
sections hold so that a test can read them. The owner kept them on Nov 21 from the proposal of
Nov 19 ([docs/12](docs/12-the-fields-standards-and-the-spec.md)).

**design-stride-threat-model.** A project that makes a security or privacy claim keeps a threat model in its
`DESIGN.md`: the attackers, by name and by what each can do; each part and port with the threats
against it, by STRIDE's six kinds (spoofing, tampering, repudiation, information disclosure,
denial of service, elevation of privilege); and for each threat what stops it, or that nothing
does yet. A test walks the model and the parts table and fails a part with no row. *Why:*
`doc-security-claim-names-attacker` asks a security claim to name its attacker, and a claim with no attacker named cannot
be checked. *Source:* Shostack, *Threat Modeling: Designing for Security* (2014); STRIDE
(Kohnfelder and Garg, Microsoft, 1999); section 3's pattern "doc checked by a test";
greenthread's design, Nov 19; the owner, Nov 21. *Checked by:* the template, which creates the section; the project's standards test,
over the model and the parts table. *Not yet checked.*

**design-quality-goal-iso-25010-checked.** Every quality goal in a project's `DESIGN.md` (arc42, section 10) names
its characteristic in ISO/IEC 25010 and the check that shows it holds; a check that needs the
real device carries the release-test mark (`test-end-to-end-marked-release-only`). *Why:* a quality goal with no
check is unchecked, and the standard's names let two repos mean the same thing by
"reliable". *Source:* ISO/IEC 25010:2023; arc42, section 10; greenthread's design, Nov 19; the
owner, Nov 21. *Checked by:* the template, which creates the quality table; the project's standards test fails a row with an empty check
column. *Not yet checked.*

**design-requirement-traceability.** Every constraint with an id in a project's `DESIGN.md` names the test that verifies
it, or says *not yet checked*. A test may name the constraints it verifies in its docstring, and
a tool writes the table from both. The same tool writes the check column that
`design-quality-goal-iso-25010-checked` asks for. *Why:* the org keeps requirements with stable ids and tests with
one claim each (`doc-requirement-has-stable-id`, `test-checks-one-behaviour`), and nothing joins them. *Source:* ISO/IEC/IEEE
29148, 6.5 (traceability); the V-model; the owner, Nov 21. *Checked by:* the tool, run in the
project's `check.sh`. *Not yet checked.*

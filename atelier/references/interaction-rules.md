# Interaction rules — how the interface moves and behaves, and where each rule comes from

Eighteen rules. Each one was written from a page that was opened and read on 27 Nov 2026; the supporting words from that page are quoted beside it. A rule whose source could not be opened is not in this file. These rules add to `design-standard.md`; they loosen nothing in it. They cover the interface people operate: what they press, open, close, fill in and wait for. The scene-setting motion of a motion-led page keeps the limits already set in `design-standard.md`.

## M. Motion
| # | Rule | Source (opened 27 Nov 2026) |
|---|---|---|
| M1 | Something a person opens, closes, presses or switches finishes moving in 100 to 500 milliseconds. Small things sit at the short end. | Nielsen Norman Group, its article on animation duration: "the duration of most animations should be in the range of 100–500 ms". |
| M2 | Leaving is shorter than arriving. | Nielsen Norman Group, its article on animation duration: "need a subtly longer duration than objects disappearing or exiting". |
| M3 | Nothing that moves across the screen moves at a constant speed; an arrival slows into place. A constant rate is only for motion that shows time itself, such as a spinner. | Nielsen Norman Group, its article on animation duration: "Completely linear motion looks weird and unnatural to users." |
| M4 | Animate position, scale, rotation and opacity through `transform` and `opacity`. Do not animate a property that makes the page lay itself out again (width, height, top, left, margin). | web.dev, its animations guide: "use the transform and opacity CSS properties as much as possible" and "Avoid any property that triggers layout or paint". |
| M5 | When the person's device asks for less motion, movement started by their action is switched off or replaced by a plain change, and the end state is still shown. | W3C, Understanding Animation from Interactions: "Motion animation triggered by interaction can be disabled". MDN, prefers-reduced-motion: "to detect if a user has enabled a setting on their device". |

## X. Behaviour
| # | Rule | Source (opened 27 Nov 2026) |
|---|---|---|
| X1 | Every action answers visibly: a pressed state, a loading state, then success or a clear failure. | Nielsen Norman Group, 10 Usability Heuristics: "keep users informed about what is going on". |
| X2 | Use the pattern people already know from other products and the platform. A new pattern needs a reason written in the SPEC. | Nielsen Norman Group, 10 Usability Heuristics: "Follow platform and industry conventions." and "people spend most of their time using digital products". |
| X3 | A person can always back out: undo where it is safe, and a clearly named way to cancel or leave everywhere else. | Nielsen Norman Group, 10 Usability Heuristics: "Support Undo and Redo." |
| X4 | Stop a mistake before it happens. An action that cannot be reversed asks first, in words that name what will happen. | Nielsen Norman Group, 10 Usability Heuristics: "present users with a confirmation option before they commit to the action". |
| X5 | Nobody has to remember something from one screen to use the next. What is needed is shown where it is needed. | Nielsen Norman Group, 10 Usability Heuristics: "Minimize the user's memory load by making elements, actions, and options visible." |
| X6 | An error message uses plain words, says exactly what is wrong and says how to fix it. What the person typed is kept. | Nielsen Norman Group, 10 Usability Heuristics: "Error messages should be expressed in plain language (no error codes)". |
| X7 | A screen shows what its task needs. Rarely used options move behind one more step. | Nielsen Norman Group, 10 Usability Heuristics: "Interfaces should not contain information that is irrelevant or rarely needed." |
| X8 | A product used every day offers a faster path for people who know it: keyboard shortcuts on desktop, gestures on touch. | Nielsen Norman Group, 10 Usability Heuristics: "Provide accelerators like keyboard shortcuts and touch gestures." |
| X9 | The main action is large and sits close to where the hand or pointer already is: the submit button by the last field, the action beside what it acts on. | Nielsen Norman Group, Fitts's Law and Its Applications in UX: "closer targets are faster to acquire." and "positioning them so that they are close to the user's most probable prior location". |
| X10 | Anything a person can press is at least 24 by 24 CSS pixels, or has that much clear space around it. | W3C, Understanding Target Size (Minimum), level AA: "at least 24 by 24 CSS pixels". |
| X11 | Long content and long forms are broken into small, clearly separated groups. There is no rule that a menu may hold only seven items. | Nielsen Norman Group, How Chunking Helps Content Processing: "breaking up content into small, distinct units of information" and "is often misunderstood to mean that humans can only process seven chunks". |
| X12 | The product does the remembering: a sensible value is already chosen, and what the person entered earlier is shown again, not asked for twice. | Nielsen Norman Group, Minimize Cognitive Load: "re-display previously entered information, or set a smart default". |
| X13 | A task ends on a clear finished state that says what happened and what comes next. | Nielsen Norman Group, Psychology for UX: "People tend to remember peak events (whether positive or negative) and final events." |

## Left out on purpose
These were considered on 27 Nov 2026 and are not here because no original source for them was opened and read: a fixed limit of 300 milliseconds; exact easing curves and spring values; the animation principles named squash and stretch, anticipation, follow-through, arcs and secondary action; and the laws named after Hick, Doherty, Von Restorff, Zeigarnik, Tesler, Postel and Parkinson, the serial position effect and the goal-gradient effect. They can be added when their sources are read. The level of M5 in its source is the strictest one (AAA); it is kept here because `design-standard.md` already asks for reduced motion to be respected.

## How the result reports it
The design table in the build result carries one more column, `interaction rules`, listing any rule that a screen breaks by its number (for example `M2, X10`) or `ok`. A rule that does not apply to a screen is not listed.

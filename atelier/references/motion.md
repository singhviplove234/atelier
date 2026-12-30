# Motion and animation - which kind, how long, and how it is checked

Added in 2.37.0 (30 Dec 2026). `design-standard.md` holds the craft of the motion layer and `interaction-rules.md` holds rules M1 to M5. This file adds what was read on 30 Dec 2026: which kind of motion suits which job, the timing that two published systems give, eight more rules with their sources, and a check that reads the project's files. It loosens nothing in those two files.

## Sources opened on 30 Dec 2026
- Material Design 3, "Easing and duration": the page on applying them and the page of tokens. Its own note says this system is no longer maintained and that Material now uses springs; the spring pages were not read.
- Nielsen Norman Group, "Executing UX Animations: Duration and Motion Characteristics", Page Laubheimer, 9 Feb 2020.
- Apple, Human Interface Guidelines, "Motion", change log to 9 Sep 2025.
- W3C, Understanding WCAG 2.2: Pause, Stop, Hide (2.2.2, level A); Three Flashes or Below Threshold (2.3.1, level A); Animation from Interactions (2.3.3, level AAA).
- web.dev, "How to create high-performance CSS animations" and "Why are some animations slow?", both last updated 6 Oct 2020.
- MDN, View Transition API (modified 28 Sep 2026) and CSS scroll-driven animations (modified 5 Oct 2026): what each is. Their browser-support tables were not read.

## A. Which kind of motion for which job
| Job | Kind | Made with | Rules |
|---|---|---|---|
| Answer a press, a switch, a hover | feedback | a CSS transition on the element | M1 to M5, N3 |
| Show one state becoming another: open, close, expand | state change | a CSS transition or keyframes | timing table below, N1 |
| Go from one view to another and keep the person oriented | view transition | the browser's own view transition where it is supported; else none | N7 |
| Bring content in as the page is read | reveal on scroll | a one-shot transition fired by an observer | `design-standard.md` |
| Tie a scene to the scroll position | scrubbed scene | scroll-driven animation in CSS where supported; else a library that earns its weight | `design-standard.md`, N7 |
| Something that moves by itself: a marquee, a carousel, a looping clip, a moving background | ambient | CSS keyframes or a muted video | N4, N5 |
| Say that work is going on | loading | a spinner or a bar; a constant rate is right here | M3 |
| A picture that moves: an animated illustration or icon | drawn animation | SVG or CSS drawn in code | N4, N5; file formats for this were not studied |
| A filmed-looking clip | generated video | a model (`generation.md`) | N4, N5 |
| A product film after launch | code-drawn film | `/pf-promo` (`launch-video.md`) | N5 |
| An object to turn or explore | 3D | `scene-3d.md` | N4 |

## B. Timing, from two published systems
| What moves | Duration | Curve |
|---|---|---|
| A tick, a toggle, a hover | about 100 ms | ease out |
| A small control or a small area | 200 ms | standard: `cubic-bezier(0.2, 0, 0, 1)` |
| Something entering the screen | 250 to 400 ms | starts fast, lands softly: `cubic-bezier(0, 0, 0, 1)`, or the stronger `cubic-bezier(0.05, 0.7, 0.1, 1)` |
| Something leaving for good | 200 ms | starts at rest, leaves fast: `cubic-bezier(0.3, 0, 1, 1)`, or the stronger `cubic-bezier(0.3, 0, 0.8, 0.15)` |
| Something that moves and stays on screen | 300 to 500 ms | standard |
| A card growing to the whole screen | 500 ms | standard on the web |
| An ambient change nobody is waiting on | up to 1000 ms | standard |

Material's tokens run from 50 ms to 1000 ms in sixteen steps; it calls 50 to 200 short, 250 to 400 medium, 450 to 600 long, and says over 600 is rare. Its strongest on-screen curve has no CSS form, and its page says to use the standard curve on the web. Nielsen Norman Group puts most animation between 100 and 500 ms, says 500 already drags, and says too long is the commoner fault. The 0.9 s reveal in `design-standard.md` sits outside both; it stays as a `brand` choice for content nobody is waiting on, and is never used on something a person operates.

## C. The rules added here
| # | Rule | Source |
|---|---|---|
| N1 | A thing that leaves and can be brought back comes to rest just off screen; a thing that leaves for good leaves at speed. Size sets the time: small area short, large area long. | Material Design 3, applying easing and duration |
| N2 | Every motion has a job that can be said in a few words: feedback, orientation, attention, or the brand's character. One with no job is removed. | Apple, Motion: add motion purposefully |
| N3 | Nothing a person does often gets added motion, and nobody waits for motion to finish before the next action is taken. | Apple, Motion: frequent interactions; let people cancel motion |
| N4 | Motion that starts by itself, runs longer than five seconds and sits beside other content has a way to pause, stop or hide it. Starting on hover, on focus or on scrolling into view counts as starting by itself. One control for everything that moves is the better form. A loader shown alone is exempt. | W3C, Pause, Stop, Hide, level A |
| N5 | Nothing flashes more than three times in a second. This holds for a generated clip and a product film as much as for a page. | W3C, Three Flashes or Below Threshold, level A |
| N6 | Motion is never the only carrier of a message: the end state says it too. Under a request for less motion, blur is no longer among the things left out; a plain change of colour or opacity that leaves size, shape and place alone still is. | Apple, Motion: make motion optional. W3C, Animation from Interactions, with its erratum on blur |
| N7 | The browser's own means come first: a view transition for a change of view, a scroll-driven animation for motion tied to scrolling. Support is read on the day of the build, and where it is missing the page works with no motion. A library is added only under the budget in `design-standard.md`. | MDN, the two pages named above |
| N8 | `will-change` is added when a fault was seen on the screen and removed when the motion ends. Smoothness is measured, with the browser's frame meter, on a cold load and on a phone. | web.dev, both pages: in its own test, moving with `top` and `left` dropped half the frames and `transform` one in a hundred |

N4 changes one thing in `design-standard.md`: the marquees and carousels named there under component sources run with a pause control, or stop within five seconds.

Apple's page also warns against sustained swinging motion, most of all near one swing in five seconds. It says so for its headset; it is kept here as a caution for a large moving background, with that limit on what the source covers.

## D. What the design hands the builder
For every thing that moves, one line in the design notes: what starts it, what changes, how long, which curve, and what a person who asked for less motion sees instead. A screen with no such lines has no motion beyond the system's defaults. The builder builds those lines and nothing more.

## E. The check
`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/motioncheck.py <the source folder>` reads the style and screen files. `FIX` lines break a sourced rule: a layout property animated (M4), or motion with no answer anywhere to a request for less motion (M5). `LOOK` lines are for a person: a transition on every property, anything over 500 ms, a constant speed, a loop, a loop quicker than three a second, a video that starts by itself and repeats with no controls, `will-change` used often. Exit 0 means no `FIX` line, 1 means at least one, 2 means it did not run.

It reads text. It cannot see the page move, it does not read durations inside script libraries, and a clean result is not proof of good motion. The screen is still watched, with motion on and with the device asking for less.

## Left out, and why
Spring values, because Material's spring pages were not read. The twelve principles of animation from film, because no original source was opened. File formats for drawn animation, and the script libraries by name, because their own documentation was not read. Browser support for view transitions and scroll-driven animations, because the tables were not read. Each can be added when its source is read.

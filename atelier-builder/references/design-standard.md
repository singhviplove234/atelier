# Design standard — the best design for each project, built on an Apple-grade foundation

Standing requirement: every product the factory designs carries Apple-level craft — the taste from Apple's Human Interface Guidelines (hierarchy, harmony, consistency) — but the **look is chosen to fit the project**, not forced into one style. A luxury brand site, a SaaS dashboard, an editorial site and a marketing landing page each deserve a different, best-in-class design; the factory evaluates the project and picks the right **design direction**, then executes it to the same high bar. Implemented for the web with free, correctly-licensed assets, never Apple's own fonts or symbols. This guides the `pf-design-system` artifact and the build; it never overrides the performance, SEO, security, compliance or simplicity contracts.

**Stack neutrality.** The craft here — the token system, hierarchy, accessibility (AA contrast, visible focus, reduced-motion) and the motion discipline — is **stack-neutral**. The default build is **Next.js + Tailwind + shadcn/ui**; on whatever stack the plan chose (`brief.stack`), apply the same rules with that stack's components and styling (SvelteKit + Tailwind, Astro, a Rails/Django view layer, a mobile UI kit, etc.). The design bar is identical on any framework; only the component source changes.

**Mobile apps.** When the plan locks a mobile stack (React Native/Expo, Flutter, SwiftUI), the app follows that platform's published human-interface rules for layout, spacing, type, controls and accessibility, on top of this contract. Apply the platform's published guidelines directly — Apple's Human Interface Guidelines for iOS, Material for Android. Two consequences: a native Apple app uses the **system font and SF Symbols** (the one place they are licensed — the web bans above do not apply there), and this is *platform convention*, not a visual style — the tokens, AA contrast, motion and budget rules here still govern, and no web site is ever styled to look like an iOS app.

## Pick the design direction (evaluate the project first)
`/pf-design` judges what the product is and sets `brief.design_direction` to the best fit; the design-system and build then execute that direction on the shared foundation below. Directions:
- **brand** — a premium/luxury or lifestyle brand, D2C, portfolio, or anything sold on feel. Cinematic and generous: large hero (image or motion), scroll-reveal and parallax, refined type pairing (a display serif/grotesque + Inter), big whitespace, tasteful micro-interactions, optional frosted glass. **Motion-led** (see below).
- **product** — a SaaS app, dashboard, internal tool. Clarity and density over flourish: strong information hierarchy, compact components, fast subtle motion only (state changes, not decoration). Apple-HIG minimal.
- **editorial** — a blog, docs, media or content site. Typography-first: a real reading rhythm, measured line length, clear headings, restrained motion.
- **marketing** — a landing/conversion page. Bold hero and one clear CTA, social proof, sectioned storytelling, light purposeful motion that guides the eye to the action.

The **foundation** (tokens, accessibility, licensed fonts/icons, the non-negotiables below) is identical across directions; only the expression — type pairing, scale of whitespace, amount and style of motion, use of imagery/glass — changes. When unsure between two directions, `/pf-design` asks one short question; otherwise it states the chosen direction in one line and proceeds.

## The principles we borrow (HIG, platform-neutral)
- **Hierarchy** — one clear focal point per screen; size, weight and spacing do the work, not boxes and lines. Primary action is obvious; secondary actions recede.
- **Harmony** — one type family, one accent colour, one spacing rhythm used everywhere; nothing arbitrary.
- **Consistency** — the same component looks and behaves the same on every screen; predictable placement of nav, actions and feedback.
- **Deference** — content first; chrome, colour and effects stay quiet so the content leads.
- **Clarity** — legible text at every size, generous whitespace, honest state and feedback.

## The system (what `pf-design-system` encodes, and the build implements)
- **Type:** `Inter` (an SF-style, open-licence web font) via `next/font`, self-hosted; optional `Newsreader`/serif for display only. A small, strict scale — about `12·14·16·18·20·24·30·36·48` px — with line-heights ~1.5 for body and ~1.1 for display. One family for UI, two weights (400/600) plus 700 for display. Never Apple's SF Pro / New York on the web (they are licensed for Apple-platform apps only — so on a **native Apple app build** the system font *is* the right choice; see Mobile apps below).
- **Spacing:** a 4-pt grid (`4·8·12·16·24·32·48·64`), used for padding, gaps and section rhythm. Consistent page gutters (16px mobile, more on desktop).
- **Colour:** one accent, a neutral grey ramp (bg / surface / border / muted-text / text), semantic success/warn/error, in light **and** dark. Contrast meets WCAG AA (body ≥ 4.5:1) — this ties into the accessibility checks already in the build.
- **Radii & elevation:** 2–3 radii (e.g. 8 / 12 / full); shadows soft and sparing for depth, not decoration.
- **Components:** Button (primary/secondary/ghost), Card, Input + field states, Nav, Hero, Footer, plus whatever the brief needs — each with hover/focus/active/disabled states and a visible keyboard focus ring.
- **Icons:** an open set — **Lucide** or **Heroicons** — never Apple SF Symbols on the web (allowed only inside a native Apple app build, where they are licensed; see Mobile apps below).
- **Motion (baseline):** short, purposeful transitions (~150–250 ms, ease-out); respect `prefers-reduced-motion`; never block interaction. The sourced limits for anything a person operates (how long, leaving shorter than arriving, never a constant speed, which properties may animate) are rules M1-M5 in `interaction-rules.md`; its rules X1-X13 cover how the interface behaves (feedback, undo, errors, target size, defaults).
- **"Liquid-glass" look (optional, tasteful):** a frosted translucent surface (`backdrop-blur` + translucent bg) may be used for a nav bar or an overlay when the direction wants a premium feel — but sparingly, always with a solid fallback and AA text contrast over it, and it must not break the performance budget (blur is costly) or `prefers-reduced-transparency`.

## Component sources (shadcn-compatible, free — adapt, don't hand-write plain Tailwind)
The build is Next.js + Tailwind, so premium UI need not be written from scratch. When a direction wants marketing or brand polish, pull sections from vetted **shadcn-compatible** sources and adapt them rather than shipping plain-Tailwind boxes:
- **shadcn/ui** — the base for forms, tables, dashboards and app UI (the `product` direction leans on this).
- **Magic UI** (free, open source) — the default for marketing/brand sections: marquees, bento grids, animated beams, animated text and number counters.
- **21st.dev** — search the wider shadcn component ecosystem when the two above don't have the piece.

Rules (these **reinforce** the contracts here, never loosen them): **copy the component source in** — we own and edit it, no new runtime dependency unless it earns its weight under the JS budget; **keep our `pf-design-system` tokens** — never import a library's demo palette, colours or fonts (that is how a page ends up looking like someone else's brand); **functional motion only**, under the motion rules below and `performance-budget.md` — never stack several animation libraries on one page; and **free tiers only** — never a paid tier or template without the user's explicit yes (`cost-posture.md`). These are sources to adapt, not a new design language: the foundation and every contract still govern.

## Motion & animation (the motion-led layer — strongest in the `brand` direction)
Motion is a design tool, used in proportion to the direction (rich for `brand`, light for `marketing`/`editorial`, minimal for `product`). The craft below is distilled from a real shipped motion-led brand site (a premium-brand site shipped in 2026); the **grammar, defaults and rules are generalizable** — re-tune the exact numbers to each project's footage and feel.

**The grammar (the discipline that makes it feel calm, not busy):** the reader's **scroll is the clock**. Every motion is one of two things — (a) **scrubbed by scroll position** (tied to how far down the page you are, via a scroll library like GSAP ScrollTrigger) or (b) a **one-shot reveal** when an element enters the viewport (a CSS transition fired once). **Nothing runs on a loop or a timer** except short in-view videos, which play only while they are actually visible and pause otherwise. Smooth-scroll weighting (e.g. Lenis `lerp ≈ 0.11`) eases fast flicks instead of snapping — optional, `brand`-only, and off under reduced-motion.

**Generalizable default values (sensible starting points — re-tune per project):**
- **Scroll-reveal:** `opacity 0 → 1`, `translateY ~24px → 0`, **~0.9 s** `cubic-bezier(.2,.7,.2,1)`; fired once by an `IntersectionObserver` (`rootMargin '0px 0px -10% 0px'`, unobserve each element after it reveals). Stagger grouped lines ~80 ms apart via `transition-delay`.
- **Parallax / depth:** move a background/hero still **~±4%** inside an `overflow:hidden` frame, with the image at **scale ~1.1** so its edges never show. Small amounts only; never on text being read.
- **Scroll-scrubbed scenes (brand hero/story):** tie a value (a frame number, a transform) to scroll with a short **scrub lag ~0.35 for a pinned scene, ~0.6 inline** (lag smooths the motion). A pinned scene is a tall section (**~175–190 vh**, footage-dependent) with a `position:sticky; top:0; height:100svh` stage inside it. Frame counts and exact scrub are **footage-tuned, not fixed**.
- **Hero element depth:** scrub a gentle `scale` (e.g. `1.04 → 0.94`) — not position jumps.
- **In-view video:** play from the start when **≥ 50 % visible**, pause when not; `playbackRate ~0.8` reads as expensive; `<video muted playsinline preload="metadata" poster>`, and call `.load()` only when the element is ~150 % of the viewport away (not on page load).
- **Nav / chrome:** toggle a `scrolled` class past **scrollY > ~64px** (background + border transition ~0.4 s) via a passive scroll listener.
- **Micro-interactions:** hover/press/focus on buttons, cards, inputs respond in **~150–350 ms** on `transform`/`opacity`/`color`; a resting still may sit slightly zoomed (`scale 1.06`) and calm to `1.02` on hover; loading, success and error states animate, never pop.
- **Page transitions:** for a static site, **none by design** — instant navigation, the hero poster paints first; add route transitions only when the direction truly needs them.

**How it is kept honest (non-negotiable — these are the rules that stop motion from wrecking the site):**
- **GPU-only.** Animate `transform`, `opacity`, `background-position` or a `<canvas>` frame — **never** layout properties, **never** `filter`, and **never** `mix-blend-mode` over a moving element (a full-screen blend costs a composite per frame and is the first thing to lag).
- **Position overlay/hero elements with the CSS `translate` property + a viewport-relative size** (e.g. `translate` with `width: min(80vw, 1500px)`), **not** a scroll library's `x`/`y` on top of a CSS transform — stacking the two **doubles the offset** and pushes the element off-screen. Verify the whole element stays visible at every width.
- **Honour `prefers-reduced-motion: reduce` fully:** don't start smooth-scroll, don't pin scenes (show the poster still), render reveal elements already-visible with no transition, keep in-view videos on their poster, and don't register parallax/sweeps. The site stays fully usable and keyboard-reachable with a visible focus ring. (A11y Lighthouse 100 is still required.)
- **Motion never gates the site** — it enhances; every action works with motion off.
- **Lazy-load heavy media in scroll order.** Load document, CSS, fonts, text and stills first; fetch heavy scene assets at `fetchpriority="low"`, only for scenes within ~150 % of the viewport, a couple in flight at most, in order; if an asset isn't ready, **hold the last frame** rather than jumping. Stays within the performance budget and its **scroll-motion weight budget** (see `performance-budget.md`).
- **Canvas (only if a scene uses one):** cap the backing store (effective DPR ~1.25 phone / ~1.5 desktop so Retina doesn't draw 2×), never wider than ~2000 px, `contain:strict; will-change:transform; backface-visibility:hidden`, 2D context `desynchronized:true`. Decode images off the main thread (a worker + `createImageBitmap`); the main thread only draws, and release bitmaps (`ImageBitmap.close()`) for scenes far off-screen so memory holds two or three scenes, not all of them.
- **Third-party scripts never run on load** — start them on interaction (e.g. a form's bot-check on focus/click), never at idle on first paint.
- **Library budget:** a scroll/animation library is added only if it earns its weight under the simplicity + JS-budget rules; prefer CSS transitions + `IntersectionObserver` for reveals and reserve a library (GSAP ScrollTrigger, Motion/Framer Motion) for scrubbed scenes or a form swap where CSS can't do it.
- **Avoid (these all shipped lag once):** full-size image sets on every device; preloading every scene at once (starves text and video); `mix-blend-mode` on canvases; a CSS image mask scrubbed every frame on a large canvas (bake the effect into the frames instead); library `x`/`y` stacked on CSS `translate`; starting third-party scripts at idle; cover-cropping square frames on portrait; and **measuring only on a warm-cache desktop** — every real lag complaint came from a cold cache, a second browser (Edge/Safari) or a real phone.

## How it is checked (build step 6 — a build-time acceptance check, not a separate harden pass)
Mostly reuses tools already in the build — this adds taste rules, not new scanners:
- Tokens from `pf-design-system` are the only source of colour/type/spacing; grep for hard-coded hex colours or arbitrary `px` font sizes outside the token set → fix.
- Exactly one `<h1>` per page and a visible type hierarchy (reuse the SEO heading check).
- Every interactive element has a visible focus state and AA contrast (reuse the accessibility/Lighthouse check; a11y ≥ 95 already required).
- `prefers-reduced-motion` and, where glass is used, `prefers-reduced-transparency` are honoured; animations use only `transform`/`opacity`/`background-position`/a canvas frame (no layout-animating jank, no `filter` or `mix-blend-mode` over a moving element) and cause no CLS. Under reduced-motion the site shows posters/already-revealed content and stays fully usable.
- Scrubbed/parallax/in-view-video scenes lazy-load their heavy media (in-view or `fetchpriority="low"`, not on first paint), and the **scroll-motion weight budget** in `performance-budget.md` is met (first-visit and full-scroll payload ceilings, no frame > 50 ms during a continuous scroll, no empty rectangle on screen). Overlay/hero elements are positioned with CSS `translate`, not library `x`/`y` stacked on it.
- The chosen `brief.design_direction` is actually expressed (a `brand` site looks premium/motion-led, a `product` app looks clean and dense) — not every project rendered as the same minimal template.
- Fonts are self-hosted `Inter` (or the chosen open font), not Apple fonts; icons are the chosen open set — no SF Symbols, no SF Pro/New York files in a **web** repo (a native Apple app build uses the system font/symbols and ships no font files).
- Spacing and radii come from the scale (no stray values). Report a short design table in `notes:`: tokens-only? · one-h1? · focus states? · reduced-motion? · fonts/icons licensed? · interaction rules (`interaction-rules.md`: the numbers a screen breaks, or ok)? — fix any "no" within the simplicity/perf/a11y limits.

The aim is Apple-grade feel — clear, calm, consistent, premium — using only assets we may freely ship, and never at the cost of speed, accessibility or the other contracts.

## The AI-look check (before any design or build is shown)
A screen can meet every rule above and still look machine-made. Before a design artifact or a built screen is offered for approval, go through this list and fix what is found - it is part of the design check, and each hit is reported with the screen it was on.
- **Colour:** a purple-to-blue or pink-to-orange gradient used because it is the default; glow and neon edges; a gradient on text; more than one accent colour; pure black on pure white with no tint.
- **Layout:** every section a centred heading with three equal cards under it; the same rounded card repeated for everything; a hero that is a headline, a sub-line and two buttons over a blurred blob; identical padding everywhere so nothing has weight.
- **Type:** one weight and one size doing all the work; headings in title case with an emoji in front; all-caps micro-labels above every heading.
- **Copy:** a headline that could sit on any product ("Unlock the power of..."); three-word slogans in a row; made-up numbers, logos or testimonials; a placeholder name that was never replaced.
- **Pictures and icons:** an emoji used as an icon; a glossy abstract shape where the product itself should be shown; stock-style people who are not the product's users; icons from two different sets.
- **Motion:** everything fading up on scroll at the same speed; hover effects on things that are not clickable.
The fix is never "remove it": it is the specific choice the design direction calls for in that place - the product shown for real, one accent used with intent, type that carries the hierarchy, words only this product could say. Report `ai-look: <n> found, <n> fixed` with the remaining ones named.

## Colour roles - a primary, an optional secondary, one contrasting accent (added 26 Dec 2026)
Source: Google's Material Design guidance - the codelab "Customizing Material color" and Android's "Color roles and tokens" page, opened 26 Dec 2026. It gives three accent roles: primary, secondary and tertiary. The tertiary role is "used for contrasting accents" that balance the primary and secondary colours or bring "heightened attention to an element", and a secondary or tertiary colour with more saturation than the primary will outshine it.
How this standard uses it - it sharpens "one accent" above and does not loosen it:
- **A palette names its roles.** One primary brand colour; optionally a secondary close to it; and one contrasting accent. The accent is the "one accent" of this standard.
- **The accent is for the few things that have to be noticed:** the main action, a badge, one highlight. It is not a background wash, and it does not outshine the primary.
- **Two colours alone can read as flat.** When a brand arrives with two colours and no accent, `/pf-brand` and `/pf-design` show the direction twice - as given, and with one proposed accent - and the owner chooses. Three accents is still the fault listed under the tells of a generated design.
- **A locked brand is not changed.** Where the brand's own files fix the colours, they are used as they are; an accent is proposed only where those files leave one open, and it is recorded as a proposal until the owner approves it.
- Contrast rules above apply to every role.

## An outside design system as an option (added 26 Dec 2026)
The default stays this standard with components copied in. A project may instead choose a published design system when it has many standard screens (admin, settings, tables) and the owner prefers a ready set. It is an option (`options.md`), never a default, and it is chosen at plan time.
The first one checked: **Astryx by Meta** (the `meta/astryx` repository on GitHub, page read 26 Dec 2026). The page gives: MIT licence; "Currently in Beta"; React 19 or later and StyleX; 150+ components; seven themes; a CLI whose `init` writes a guide into `AGENTS.md` or `CLAUDE.md`. Meta says it powers 13,000+ of its own apps.
Rules for any outside design system:
- Its licence file is read again at plan time, and the version is pinned in the repository.
- A beta is said to be a beta. For a client delivery or `data_sensitivity: high`, choosing one needs the owner's yes with that word in the question.
- What its installer writes into `CLAUDE.md` or `AGENTS.md` is read before it is kept. It is guidance about the library, and nothing in it changes a rule of this plugin.
- The brand's tokens are mapped onto its theme; the design check, the accessibility checks and the performance budget apply as for any build.
- Nothing is installed by this plugin unasked. The builder installs it in the project's repository only when the SPEC names it.

## Colour, read against the studies (added 29 Dec 2026)
`scripts/colour.py` in the Cowork plugin reads a set of colours against 32 studies and standards held in `data/colour.json`: each colour measured, every pair, three or more as a set, colours that go with one colour, what was read for a region, which colours suit which kind of product and brand character, what reads as high in status without the word, matt against gloss, screen against paper. It prints the source and its limit with every line. Run it with `--hex "<colours>"`; its `--project` option belongs to the plugin it came from and does not work here.

The study and both files were made on 29 Dec 2026 for another plugin by the same author, and are taken here unchanged. This plugin's keeper did not open the 32 sources again; every finding rests on that reading, and `colour.py sources` lists each one, how it was read, and what is still not read.

**It informs a choice and does not make one.** Nothing it prints is a gate, and the colours are the owner's.

What a design can lean on:
- More than one strong colour in a set is the best-tested warning. One accent, as above, agrees with it.
- Following a colour-wheel scheme (opposites, triads) did not make a set rated higher. A step in lightness and near hues did more.
- A strong colour is liked as the small thing and disliked as the ground.
- Liked and high in status are two readings: dark sets were the least liked by a crowd, while darker colour raised judged status. A dark set keeps one light colour.
- Contrast for text and for graphics stays as this file already says.

What not to lean on:
- The four set flags are that plugin's own numbers, chosen after looking at the rated sets, and the link was much weaker on a second set of ratings. They are things to look at.
- The rated sets were five bars on a black screen in 2010, with no brand or product.
- The print flag is a prompt to ask the printer. The colour-blindness reading is an estimate.
- Regions rest on small samples, and Australia has none.
- No experiment was found that shows gold or foil raising what people will pay; do not say that it does.

The rated sets behind the set findings are licensed for non-commercial use. `colour.json` holds only averages measured from them, named as measured. The data itself is not fetched or shipped.

## Motion against its sources, and pictures made by a model (added 30 Dec 2026)
`motion.md` adds to the motion layer above: which kind of motion suits which job, timing from two published systems, rules N1 to N8 with the page each was read on, and `scripts/motioncheck.py`, which reads the project's files. Two points in this file change with it. A marquee, a carousel, a looping clip or any motion that starts by itself and runs longer than five seconds beside other content carries a way to pause, stop or hide it; that covers the marquees named under component sources. Under a request for less motion, blur is treated as motion.

`generation.md` holds the rules for a picture, a clip, a sound or a 3D object made by a model during design: the cost agreed before each job, each result checked at full size, each kept asset recorded in the project folder, and what a generated asset never stands in for.

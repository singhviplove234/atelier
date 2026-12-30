#!/usr/bin/env python3
"""Motion check - reads a project's style and screen files for motion that breaks the rules in motion.md.

  python motioncheck.py <file or folder> [more ...] [--json]

Read-only. Standard library only. Makes no network call and writes no file.
It reads .css .scss .html .htm .js .jsx .ts .tsx .vue .svelte .astro files; it skips node_modules,
build output, hidden folders, minified files and files over 1 MB.

Two levels. FIX: a rule with a source is broken (motion.md names the source). LOOK: a person looks
and decides; nothing here is wrong by itself. The check reads text, so it cannot see how the page
moves: a clean result does not prove the motion is good, and the screen is still watched.

Codes: layout (a layout property is animated), reduced (motion with no answer to a request for less
motion anywhere in the files read), all (transition on every property), long (over 500 ms),
linear (constant speed), loop (runs without end), flash (a loop quicker than three a second),
autoplay (a video that starts by itself and repeats, with no controls), willchange (used often).

Exit code: 0 no FIX line, 1 at least one FIX line, 2 not run (the reason is printed).
"""
import json, os, re, sys

EXT = (".css", ".scss", ".html", ".htm", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro")
SKIP = {"node_modules", "dist", "build", "out", "coverage", "vendor", "__pycache__"}
LAYOUT = r"(?:width|height|min-width|max-width|min-height|max-height|top|left|right|bottom|inset|margin(?:-[a-z-]+)?|padding(?:-[a-z-]+)?)"
WHY = {
    "layout": "a layout property is animated; move, size and show things through transform and opacity (web.dev, animations guide)",
    "reduced": "these files move things and nothing in them answers a request for less motion (prefers-reduced-motion); W3C, Animation from Interactions",
    "all": "every property that changes is animated, layout included; name the properties",
    "long": "longer than 500 ms; right only for a large move or an ambient change nobody is waiting on (Nielsen Norman Group; Material Design duration tokens)",
    "linear": "constant speed; right only for motion that shows time itself, such as a spinner (Nielsen Norman Group)",
    "loop": "runs without end; beside other content it needs a way to pause, stop or hide it, or it ends within five seconds (W3C, Pause, Stop, Hide, level A)",
    "flash": "a loop this quick can pass three changes a second; check it against the three-flashes rule (W3C, level A)",
    "autoplay": "a video that starts by itself and repeats needs a way to pause, stop or hide it when it runs past five seconds beside other content (W3C, Pause, Stop, Hide)",
    "willchange": "will-change is used often; it is for a problem that was seen, and each use costs memory (web.dev)",
}
REDUCED = re.compile(r"prefers-reduced-motion|useReducedMotion|motion-reduce:|motion-safe:|reducedMotion|MotionConfig")
MOVES = re.compile(r"@keyframes|\btransition\s*:|\banimation\s*:|\btransition-|\banimate-[a-z]|framer-motion|motion/react|\bgsap\b|ScrollTrigger|\.animate\(")


def fail(why):
    print(f"motioncheck: not run ({why})")
    sys.exit(2)


def files(paths):
    out = []
    for p in paths:
        if os.path.isfile(p):
            out.append(p)
        elif os.path.isdir(p):
            for root, dirs, names in os.walk(p):
                dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith("."))
                for n in sorted(names):
                    out.append(os.path.join(root, n))
        else:
            fail(f"no such file or folder: {p}")
    keep = []
    for f in out:
        low = f.lower()
        if not low.endswith(EXT) or ".min." in os.path.basename(low):
            continue
        try:
            if os.path.getsize(f) > 1_000_000:
                continue
        except OSError:
            continue
        keep.append(f)
    return keep


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError as e:
        fail(f"cannot read {path}: {e}")


def ms(value, unit):
    return float(value) * (1000.0 if unit == "s" else 1.0)


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def scan(path, text, found):
    def add(code, level, pos, what):
        found.append({"code": code, "level": level, "file": path, "line": line_of(text, pos), "text": " ".join(what.split())[:120], "why": WHY[code]})

    # transition declarations
    for m in re.finditer(r"\btransition(-property)?\s*:\s*([^;{}]+)", text):
        val = m.group(2)
        if re.search(r"(?<![\w-])" + LAYOUT + r"(?![\w-])", val):
            add("layout", "FIX", m.start(), m.group(0))
        if not m.group(1):
            if re.search(r"(?<![\w-])all(?![\w-])", val):
                add("all", "LOOK", m.start(), m.group(0))
            if re.search(r"(?<![\w-])linear(?![\w(-])", val):
                add("linear", "LOOK", m.start(), m.group(0))
            t = re.search(r"(?<![\w.-])(\d*\.?\d+)(ms|s)\b", val)
            if t and ms(t.group(1), t.group(2)) > 500:
                add("long", "LOOK", m.start(), m.group(0))
    for m in re.finditer(r"\btransition-duration\s*:\s*(\d*\.?\d+)(ms|s)\b", text):
        if ms(m.group(1), m.group(2)) > 500:
            add("long", "LOOK", m.start(), m.group(0))
    for m in re.finditer(r"\btransition-timing-function\s*:\s*linear\s*[;}]", text):
        add("linear", "LOOK", m.start(), m.group(0))

    # keyframes that set a layout property
    for m in re.finditer(r"@keyframes\s+([\w-]+)\s*\{", text):
        depth, i = 1, m.end()
        while i < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            i += 1
        body = text[m.end():i]
        hit = re.search(r"(?:^|[;{\s])(" + LAYOUT + r")\s*:", body)
        if hit:
            add("layout", "FIX", m.start(), f"@keyframes {m.group(1)} sets {hit.group(1)}")

    # loops
    for m in re.finditer(r"\banimation(?:-iteration-count)?\s*:\s*([^;{}]+)", text):
        val = m.group(1)
        if re.search(r"(?<![\w-])infinite(?![\w-])", val):
            add("loop", "LOOK", m.start(), m.group(0))
            t = re.search(r"(?<![\w.-])(\d*\.?\d+)(ms|s)\b", val)
            if t and 0 < ms(t.group(1), t.group(2)) < 334:
                add("flash", "LOOK", m.start(), m.group(0))
    for m in re.finditer(r"\brepeat\s*:\s*(Infinity|-1)\b", text):
        add("loop", "LOOK", m.start(), m.group(0))

    # utility classes
    for m in re.finditer(r"(?<![\w-])transition-all(?![\w-])", text):
        add("all", "LOOK", m.start(), m.group(0))
    for m in re.finditer(r"(?<![\w-])duration-(\d{3,5})(?![\w-])", text):
        if int(m.group(1)) > 500:
            add("long", "LOOK", m.start(), m.group(0))
    for m in re.finditer(r"(?<![\w-])ease-linear(?![\w-])", text):
        add("linear", "LOOK", m.start(), m.group(0))
    for m in re.finditer(r"(?<![\w-])animate-(ping|pulse|bounce|marquee[\w-]*)(?![\w-])", text):
        add("loop", "LOOK", m.start(), m.group(0))

    # a video that starts by itself and repeats, with no controls
    for m in re.finditer(r"<video\b[^>]*>", text, re.I | re.S):
        tag = m.group(0)
        if re.search(r"\bautoplay\b", tag, re.I) and re.search(r"\bloop\b", tag, re.I) and not re.search(r"\bcontrols\b", tag, re.I):
            add("autoplay", "LOOK", m.start(), tag)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    if any(f != "--json" for f in flags):
        fail("the only option is --json")
    if not args:
        fail("give a file or a folder to read")
    fs = files(args)
    if not fs:
        fail("no style or screen file found there")
    found, moving, answered, wc = [], [], False, []
    for f in fs:
        text = read(f)
        if REDUCED.search(text):
            answered = True
        if MOVES.search(text):
            moving.append(f)
        for m in re.finditer(r"\bwill-change\s*:|\bwillChange\b", text):
            wc.append((f, line_of(text, m.start())))
        scan(f, text, found)
    if moving and not answered:
        found.insert(0, {"code": "reduced", "level": "FIX", "file": moving[0], "line": 1, "text": f"{len(moving)} file(s) with motion, none answers a request for less motion", "why": WHY["reduced"]})
    if len(wc) > 3:
        found.append({"code": "willchange", "level": "LOOK", "file": wc[0][0], "line": wc[0][1], "text": f"will-change appears {len(wc)} times", "why": WHY["willchange"]})
    fix = sum(1 for f in found if f["level"] == "FIX")
    look = len(found) - fix
    result = {"files": len(fs), "moving": len(moving), "fix": fix, "look": look, "found": found,
              "limit": "reads text only; it does not see the page move"}
    if "--json" in flags:
        print(json.dumps(result, indent=1))
    else:
        for f in found:
            print(f"{f['level']:4} {f['code']:10} {f['file']}:{f['line']}  {f['text']}\n     {f['why']}")
        if not moving:
            print(f"motioncheck: {len(fs)} file(s) read, no motion found in them.")
        print(f"motioncheck: {len(fs)} file(s) read, {len(moving)} with motion, {fix} FIX, {look} LOOK. It reads text only; the screen is still watched.")
    sys.exit(1 if fix else 0)


if __name__ == "__main__":
    main()

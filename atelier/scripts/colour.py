#!/usr/bin/env python3
"""colour.py - what was read about colour, applied to a set of colours: which go together, what they mean where,
which suit what, what reads as high in status without the word, and whether everyone can read them.

  colour.py read     (--hex "#1B1A17 #F4EFE6 #7A3B2E" | --project DIR)   each colour measured, every pair read against the studies, three or more read as a set
  colour.py partners --hex "#1F4D3A"                                     colours that go with one colour, each with the finding behind it
  colour.py region   --name india|uae|china|europe|canada|us|japan|russia|uk|australia   what was read for that place, and what was not
  colour.py fit      [--product does_a_job|pleasure_or_show] [--character sincerity|excitement|competence|sophistication|ruggedness]
  colour.py quiet    [--hex "..." | --project DIR]                        what reads as high in status without the word; a set read against it
  colour.py finish                                                       matt, gloss and metal: what was read, and what was not
  colour.py print    [--hex "..." | --project DIR]                        screen against paper; strong colours flagged to be proofed
  colour.py sources                                                      every source, what it gave and its limit

It informs and never refuses: the colours are the owner's. Every line names its source; a number that is this plugin's own says so.
"""
import argparse, json, math, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")


def rules(): return json.loads((HERE.parent / "data" / "colour.json").read_text("utf-8"))


def _src(R, i):
    s = next((x for x in R["sources"] if x["id"] == i), None)
    return f"{s['who']}. Limit: {s['limit']}" if s else i


def _lin(hx):
    c = [int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]


def _enc(lin):
    out = []
    for x in lin:
        x = min(1.0, max(0.0, x)); out.append(round(255 * (12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055)))
    return "#%02X%02X%02X" % tuple(out)


def _mul(m, v): return [sum(m[r][k] * v[k] for k in range(3)) for r in range(3)]


def _inv(m):
    (a, b, c), (d, e, f), (g, h, i) = m; det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    return [[(e * i - f * h) / det, (c * h - b * i) / det, (b * f - c * e) / det], [(f * g - d * i) / det, (a * i - c * g) / det, (c * d - a * f) / det], [(d * h - e * g) / det, (b * g - a * h) / det, (a * e - b * d) / det]]


def oklab_of_linear(lin, R=None):
    O = (R or rules())["seen_by_all"]["oklab"]
    lms = [math.copysign(abs(x) ** (1 / 3), x) for x in _mul(O["m1"], lin)]
    return _mul(O["m2"], lms)


def oklch(hx, R=None):
    """Lightness (0 to 1), chroma (strength of colour) and hue angle of a screen colour (Ottosson's space)."""
    L, a, b = oklab_of_linear(_lin(hx), R); return L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360


def from_oklch(L, C, h, R=None):
    """A screen colour from lightness, chroma and hue; chroma is lowered until the screen can show it."""
    O = (R or rules())["seen_by_all"]["oklab"]; i2, i1 = _inv(O["m2"]), _inv(O["m1"])
    for k in range(40):
        c = C * (1 - k / 40.0); a, b = c * math.cos(math.radians(h)), c * math.sin(math.radians(h))
        lin = _mul(i1, [x ** 3 for x in _mul(i2, [L, a, b])])
        if all(-0.0005 <= x <= 1.0005 for x in lin): return _enc(lin)
    return _enc(_mul(i1, [x ** 3 for x in _mul(i2, [L, 0, 0])]))


def contrast(a, b):
    def lum(hx): r, g, bl = _lin(hx); return 0.2126 * r + 0.7152 * g + 0.0722 * bl
    la, lb = sorted((lum(a), lum(b)), reverse=True); return (la + 0.05) / (lb + 0.05)


def name(hx, R=None):
    R = R or rules(); L, C, h = oklch(hx, R); N = R["hue_names"]
    if C < N["grey_chroma_max"]: return "white" if L > 0.93 else "black" if L < 0.25 else "grey"
    n = next(nm for top, nm in N["bounds"] if h < top)
    if n == "orange" and L < 0.55: return "brown"
    if n == "yellow" and L < 0.6: return "olive"
    return n


def hue_gap(h1, h2): d = abs(h1 - h2) % 360; return min(d, 360 - d)


def as_seen_without(hx, which, R=None):
    R = R or rules(); return _enc(_mul(R["seen_by_all"]["cvd"]["matrices"][which], _lin(hx)))


def _dist(a, b, R): x, y = oklab_of_linear(_lin(a), R), oklab_of_linear(_lin(b), R); return math.dist(x, y)


def read(colours):
    """colours: [{"hex", "name"?, "role"?}]. Each colour measured and every pair read against the studies."""
    R = rules(); T = R["together"]; A = R["seen_by_all"]; Q = R["quiet"]; out = {"colours": [], "pairs": [], "notes": []}
    for c in colours:
        if not HEX.match(str(c.get("hex", ""))): raise ValueError(f"{c.get('hex')} is not a colour written like #1B1A17.")
        L, C, h = oklch(c["hex"], R)
        out["colours"].append({"hex": c["hex"].upper(), "name": c.get("name") or name(c["hex"], R), "role": c.get("role"), "reads_as": name(c["hex"], R), "lightness": round(L, 2), "chroma": round(C, 3), "hue": round(h),
                               "muted": C <= Q["muted_chroma_max"], "deep": L <= Q["deep_lightness_max"]})
    cs = out["colours"]
    for i in range(len(cs)):
        for j in range(i + 1, len(cs)):
            a, b = cs[i], cs[j]; grey = min(a["chroma"], b["chroma"]) < R["hue_names"]["grey_chroma_max"]; g = None if grey else hue_gap(a["hue"], b["hue"]); dl = abs(a["lightness"] - b["lightness"]); k = contrast(a["hex"], b["hex"]); says = []
            if grey: says.append("One of the two has no hue of its own, so hue does not come into it; a neutral goes with any colour.")
            elif g <= T["near_deg"]: says.append("Same or neighbouring hue: the kind of pair judged to go together best.")
            elif g >= T["far_deg"]: says.append("Far apart in hue: judged to go together least as a pair. It is the pairing for one small thing that must stand out on a ground, not for two equal areas.")
            else: says.append("Hues a middle distance apart: neither the harmony of neighbours nor the pop of a far accent.")
            if dl < T["light_gap_min"]: says.append(f"Nearly the same lightness ({dl:.2f} apart): a step in lightness is what makes a pair liked, and without one the edge between them swims.")
            if a["chroma"] + b["chroma"] > 0.3 and not grey: says.append("Both strong: saturated colour on saturated colour gave the least liked pairs, red worst of all. Mute one.")
            use = "text" if k >= A["contrast"]["text"] else "large text and graphics only" if k >= A["contrast"]["graphic"] else "neither text nor a meaningful graphic"
            cv = []
            for w, label in (("no_red_cones", "without working red cones"), ("no_green_cones", "without working green cones")):
                d0 = _dist(a["hex"], b["hex"], R); d1 = _dist(as_seen_without(a["hex"], w, R), as_seen_without(b["hex"], w, R), R)
                if d0 >= A["cvd"]["apart_min"] and d1 < A["cvd"]["apart_min"]: cv.append(label)
            if cv: says.append("May read as one colour to a person " + " or ".join(cv) + " (an estimate): do not let these two carry a difference by colour alone.")
            out["pairs"].append({"a": a["hex"], "b": b["hex"], "hue_apart": None if g is None else round(g), "lightness_apart": round(dl, 2), "contrast": round(k, 2), "one_on_the_other": use, "says": says, "source": "schloss-palmer-2011; wcag-contrast; machado-2009"})
    strong = [c for c in cs if c["chroma"] > 0.15]
    if len(strong) > 1: out["notes"].append(f"{len(strong)} strong colours ({', '.join(c['hex'] for c in strong)}). A strong colour was liked as the small figure and disliked as the ground; one is easier to place than several.")
    if len(cs) >= 3: out["set"] = _set(cs, R)
    out["notes"].append(T["numbers_are"]); out["notes"].append("The pair studies are of a square on a ground, judged by small groups of students; the study of sets is of five bars on black, rated by a crowd. They say what tends to be so, not what this brand must do.")
    return out


def _set(cs, R):
    """Three or more colours read as a set, against the rated sets of odonovan-2011."""
    S = R["sets"]; N = S["set"]; Ls = [c["lightness"] for c in cs]; rng = max(Ls) - min(Ls); mean = sum(Ls) / len(Ls); strong = [c for c in cs if c["chroma"] > 0.15]
    close = min((_dist(a["hex"], b["hex"], R), a["hex"], b["hex"]) for i, a in enumerate(cs) for b in cs[i + 1:]); says, flags = [], 0
    if len(strong) > N["strong_max"]: flags += 1; says.append(f"{len(strong)} strong colours: in the rated sets each strong colour more went with a lower rating (3.11 with none, 2.57 with five).")
    else: says.append("At most one strong colour: the best-rated kind of set.")
    if rng < N["range_min"]: flags += 1; says.append(f"Lightness range {rng:.2f}: the colours sit close in lightness; sets under 0.3 were rated lower, under 0.1 lowest.")
    elif rng > N["range_max"]: flags += 1; says.append(f"Lightness range {rng:.2f}: from near black to near white in one set; sets over 0.7 were rated lower. On a page a near-black ink and a near-white ground are normal: this flag is about colours shown as equals.")
    else: says.append(f"Lightness range {rng:.2f}: inside the range the best-rated sets had (0.3 to 0.7).")
    if mean < N["mean_lightness_min"]: flags += 1; says.append(f"Average lightness {mean:.2f}: a dark set; dark sets were the worst rated by people at large. Dark can still be right for status: liked and high in status are different things.")
    if close[0] < N["closest_min"]: flags += 1; says.append(f"{close[1]} and {close[2]} are {close[0]:.3f} apart: nearly one colour. Sets with two colours this alike were rated lower; make them one or move them apart.")
    return {"colours": len(cs), "lightness_range": round(rng, 2), "average_lightness": round(mean, 2), "strong_colours": len(strong), "closest_two": [close[1], close[2], round(close[0], 3)], "flags": flags, "says": says,
            "rated_sets_with_this_many_flags": next((f"{n} of the 10,743 rated sets raised {k} flag(s); their average rating was {r} of 5 (all sets: 2.98)" for k, n, r in S["measured"]["by_flags"] if k == flags), None),
            "numbers_are": S["numbers_are"], "limit": S["measured"]["limit"], "source": N["source"]}


def finish():
    F = rules()["finish"]; return {"what": F["what"], "findings": F["findings"], "reading": F["reading"], "not_read": F["not_read"]}


def printing(colours=None):
    R = rules(); P = R["print"]; out = {"what": P["what"], "findings": P["findings"], "reading": P["reading"], "proof": []}
    for c in (read(colours)["colours"] if colours else []):
        if c["chroma"] > P["strong_chroma"]: out["proof"].append(f"{c['hex']} ({c['reads_as']}, chroma {c['chroma']}): strong; ask the printer for a proof on the real stock, or for its own mixed ink.")
    return out


def partners(hx):
    """Colours that go with one colour, each with the finding behind it."""
    if not HEX.match(hx): raise ValueError(f"{hx} is not a colour written like #1B1A17.")
    R = rules(); L, C, h = oklch(hx, R); light = L < 0.6; out = []
    add = lambda what, col, why, src: out.append({"what": what, "hex": col, "reads_as": name(col, R), "contrast_with_it": round(contrast(hx, col), 2), "why": why, "source": src})
    add("a ground or an ink of its own hue", from_oklch(0.95 if light else 0.2, 0.012, h, R), "the same hue with almost no colour and a large step in lightness: alike in hue, different in lightness", "schloss-palmer-2011; ou-luo-2008")
    add("its own tint or shade", from_oklch(min(0.9, L + 0.3) if light else max(0.25, L - 0.3), C * 0.5, h, R), "same hue, a clear step in lightness, less saturated: the most harmonious kind of pair", "schloss-palmer-2011")
    for d in (-28, 28): add("a neighbour", from_oklch(min(0.88, L + 0.22) if light else max(0.28, L - 0.22), C * 0.6, (h + d) % 360, R), "a neighbouring hue, lighter or darker and more muted", "schloss-palmer-2011")
    add("one small accent", from_oklch(0.72 if light else 0.5, max(0.11, min(0.16, C)), (h + 180) % 360, R), "a far hue with a step in lightness, for the one thing that must be seen; kept small, never an equal area. Opposite hues gave no general gain as a pair", "schloss-palmer-2011")
    return {"of": hx.upper(), "reads_as": name(hx, R), "lightness": round(L, 2), "chroma": round(C, 3), "hue": round(h), "partners": out,
            "say": "These are worked out from the findings, not taken from a brand. Each still has to come from something the brand owns (brandbook.py propose asks where), and none may be a rival's."}


def region(n):
    R = rules()["regions"]; k = re.sub(r"[\s-]+", "_", str(n).strip().lower()); k = R["aliases"].get(k, k)
    if k not in R["by_region"]: raise ValueError("--name is one of " + ", ".join(sorted(R["by_region"])) + ".")
    return {"region": k, "everywhere": R["everywhere"], "read": R["by_region"][k]["read"], "not_read": R["by_region"][k]["not_read"]}


def quiet(colours=None):
    R = rules(); Q = R["quiet"]; out = {"findings": Q["findings"], "reading": Q["reading"], "numbers_are": Q["numbers_are"]}
    if colours:
        cs = read(colours)["colours"]; meets, watch = [], []
        (meets if any(c["deep"] for c in cs) else watch).append("A dark or deep colour is in the set." if any(c["deep"] for c in cs) else "No colour in the set is dark or deep; darker colour raised judged status.")
        loud = [c for c in cs if not c["muted"] and c["chroma"] > 0.15]
        (watch if len(loud) > 1 else meets).append(f"{len(loud)} strong colours: muted colour raised a luxury brand's judged status, and strong colour reads as bigger and louder." if len(loud) > 1 else "At most one strong colour; the rest are muted.")
        (meets if len(cs) <= 3 else watch).append(f"{len(cs)} colours." + (" Few colours." if len(cs) <= 3 else " More than three: each one more is one more thing competing."))
        light = any(c["lightness"] >= Q["light_lightness_min"] for c in cs)
        (meets if light else watch).append("A light colour is in the set." if light else "Nothing in the set is light: the darkest sets were the worst rated by people at large. Status and liking are different things; keep one light colour for the ground or the type.")
        out.update(set=cs, meets=meets, watch=watch)
    return out


def _project_colours(project_dir):
    import brandbook
    return brandbook._need(project_dir)["colours"]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for n in ("read", "quiet"):
        c = sub.add_parser(n); c.add_argument("--hex"); c.add_argument("--project"); c.add_argument("--json", action="store_true")
    p = sub.add_parser("partners"); p.add_argument("--hex", required=True); p.add_argument("--json", action="store_true")
    r = sub.add_parser("region"); r.add_argument("--name", required=True)
    f = sub.add_parser("fit"); f.add_argument("--product"); f.add_argument("--character")
    sub.add_parser("sources"); sub.add_parser("finish")
    pr = sub.add_parser("print"); pr.add_argument("--hex"); pr.add_argument("--project")
    a = ap.parse_args(argv); R = rules()
    try:
        cols = None
        if a.cmd in ("read", "quiet", "print"):
            cols = _project_colours(a.project) if a.project else [{"hex": h} for h in re.findall(r"#[0-9A-Fa-f]{6}", a.hex or "")] or None
        if a.cmd == "read":
            if not cols: raise ValueError("Give --hex with the colours, or --project.")
            o = read(cols)
            if a.json: print(json.dumps(o, indent=1, ensure_ascii=False)); return 0
            for c in o["colours"]: print(f"{c['hex']} {c['name']}{' (' + c['role'] + ')' if c['role'] else ''}: reads as {c['reads_as']}; lightness {c['lightness']}, chroma {c['chroma']}, hue {c['hue']}{'; muted' if c['muted'] else ''}{'; deep' if c['deep'] else ''}")
            for p_ in o["pairs"]:
                print(f"\n{p_['a']} with {p_['b']}: contrast {p_['contrast']} to 1 (one on the other: {p_['one_on_the_other']}); hue {p_['hue_apart'] if p_['hue_apart'] is not None else '-'} degrees apart, lightness {p_['lightness_apart']} apart")
                for s in p_["says"]: print("  - " + s)
            if o.get("set"):
                t = o["set"]; print(f"\nAs a set of {t['colours']}: {t['flags']} of four flags.")
                for x in t["says"]: print("  - " + x)
                if t["rated_sets_with_this_many_flags"]: print("  " + t["rated_sets_with_this_many_flags"] + f". ({_src(R, t['source'])})")
                print("  " + t["numbers_are"])
            for n in o["notes"]: print("\nNote - " + n)
        elif a.cmd == "partners":
            o = partners(a.hex)
            if a.json: print(json.dumps(o, indent=1, ensure_ascii=False)); return 0
            print(f"{o['of']} reads as {o['reads_as']} (lightness {o['lightness']}, chroma {o['chroma']}, hue {o['hue']})")
            for x in o["partners"]: print(f"- {x['what']}: {x['hex']} ({x['reads_as']}), contrast {x['contrast_with_it']} to 1. {x['why']}. [{x['source']}]")
            print(o["say"])
        elif a.cmd == "region":
            o = region(a.name); print(f"# {o['region']}\nEverywhere:")
            for x in o["everywhere"]: print(f"- {x['says']}. ({_src(R, x['source'])})")
            print("Here:" if o["read"] else "Here: nothing was read.")
            for x in o["read"]: print(f"- {x['says']}. ({_src(R, x['source'])})")
            print("Not read: " + o["not_read"])
        elif a.cmd == "fit":
            F = R["fit"]; print(F["what"])
            for k, v in F["product"].items():
                if not a.product or a.product == k: print(f"- A product that is for {k.replace('_', ' ')} ({v['examples']}): {', '.join(v['colours'])}. ({_src(R, v['source'])})")
            for k, v in F["character"].items():
                if not a.character or a.character == k:
                    more = "".join(f"; {w}: {', '.join(v[key])}" for key, w in (("partly", "partly"), ("not_found", "looked for and not found"), ("against", "counts against")) if v.get(key))
                    print(f"- {k}: {', '.join(v['colours'])}{more}; {v['saturation']} saturation strengthens it ({v['saturation_read']}). ({_src(R, v['source'])})")
            if a.product and a.product not in F["product"]: raise ValueError("--product is does_a_job or pleasure_or_show.")
            if a.character and a.character not in F["character"]: raise ValueError("--character is one of " + ", ".join(F["character"]) + ".")
            for x in F["also"]: print(f"- {x['says']}. ({_src(R, x['source'])})")
            print("Counts of logo colours by industry: " + F["industry_counts"])
        elif a.cmd == "quiet":
            o = quiet(cols); print(R["quiet"]["what"])
            for x in o["findings"]: print(f"- {x['says']}. ({_src(R, x['source'])})")
            print("Put together: " + o["reading"])
            for x in o.get("meets", []): print("Meets - " + x)
            for x in o.get("watch", []): print("Look at - " + x)
            print("Note - " + o["numbers_are"])
        elif a.cmd == "finish":
            o = finish(); print(o["what"])
            for x in o["findings"]: print(f"- {x['says']}. ({_src(R, x['source'])})")
            print("Put together: " + o["reading"]); print("Not read: " + o["not_read"])
        elif a.cmd == "print":
            o = printing(cols); print(o["what"])
            for x in o["findings"]: print(f"- {x['says']}. ({_src(R, x['source'])})")
            for x in o["proof"]: print("Proof - " + x)
            print("Put together: " + o["reading"])
        else:
            for s in R["sources"]: print(f"- {s['who']}\n    {s['url']} (opened {s['opened']}, {s['how']})\n    Gave: {s['gave']}\n    Limit: {s['limit']}")
            print("\nNot read:\n" + "\n".join("- " + x for x in R["not_read"]))
        return 0
    except (ValueError, OSError) as e:
        print("colour: " + str(e)); return 2


if __name__ == "__main__":
    sys.exit(main())

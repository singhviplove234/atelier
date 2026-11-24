#!/usr/bin/env python3
"""Design check - how alike is each built screen to its approved design image?

  python design-check.py <design image or folder> <screen image or folder> [--min 90] [--json]

Read-only. Standard library only. Makes no network call and writes no file.
Folders are paired by file name (the part before .png). A screen with no design image of the same
name is listed as "no design image" - that one is compared by eye.

For each pair both pictures are shrunk to the same small grid (the same width, the top of the page
down to the shorter one's end) and every cell is compared. "alike" is the share of cells whose colour
is within a small tolerance. The page is also split into thirds, top to bottom, so the result says
where to look. A different page length is reported as its own number.

The number guides the eye; it never replaces it. "close" does not prove every element and every word
is present - that check stays with the reviewer.

Exit code: 0 every pair is close, 1 at least one pair says look, 2 not run (the reason is printed).
"""
import json, os, struct, sys, zlib

GRID_W = 96      # cells across
TOL = 28         # largest colour difference (0-255, any channel) that still counts as the same


def fail(why):
    print(f"design-check: not run ({why})")
    sys.exit(2)


def read_png(path):
    """Decode an 8-bit, non-interlaced PNG to (width, height, rows of RGB bytes)."""
    b = open(path, "rb").read()
    if b[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    pos, idat, pal, w = 8, [], None, None
    while pos + 8 <= len(b):
        n, kind = struct.unpack(">I4s", b[pos:pos + 8])
        body = b[pos + 8:pos + 8 + n]
        pos += 12 + n
        if kind == b"IHDR":
            w, h, depth, ctype, _c, _f, lace = struct.unpack(">IIBBBBB", body)
            if depth != 8 or lace != 0 or ctype not in (0, 2, 3, 4, 6):
                raise ValueError("only 8-bit, non-interlaced PNG files are read")
        elif kind == b"PLTE":
            pal = body
        elif kind == b"IDAT":
            idat.append(body)
        elif kind == b"IEND":
            break
    if w is None or not idat:
        raise ValueError("the PNG has no picture data")
    if w * h > 60_000_000:
        raise ValueError("the picture is too large")
    ch = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[ctype]
    stride = w * ch
    raw = zlib.decompress(b"".join(idat))
    if len(raw) < (stride + 1) * h:
        raise ValueError("the PNG is cut short")
    rows, prev = [], bytearray(stride)
    for y in range(h):
        i = y * (stride + 1)
        f, line = raw[i], bytearray(raw[i + 1:i + 1 + stride])
        if f == 1:
            for x in range(ch, stride):
                line[x] = (line[x] + line[x - ch]) & 255
        elif f == 2:
            for x in range(stride):
                line[x] = (line[x] + prev[x]) & 255
        elif f == 3:
            for x in range(stride):
                line[x] = (line[x] + (((line[x - ch] if x >= ch else 0) + prev[x]) >> 1)) & 255
        elif f == 4:
            for x in range(stride):
                a = line[x - ch] if x >= ch else 0
                c = prev[x - ch] if x >= ch else 0
                p = a + prev[x] - c
                pa, pb, pc = abs(p - a), abs(p - prev[x]), abs(p - c)
                line[x] = (line[x] + (a if pa <= pb and pa <= pc else prev[x] if pb <= pc else c)) & 255
        elif f != 0:
            raise ValueError("the PNG uses an unknown filter")
        rows.append(line)
        prev = line
    return w, h, ch, ctype, pal, rows


def grid(img, rows_wanted, px_h):
    """Average the top px_h pixel rows into rows_wanted x GRID_W cells of (r, g, b)."""
    w, _h, ch, ctype, pal, rows = img
    out = []
    for gy in range(rows_wanted):
        y0, y1 = gy * px_h // rows_wanted, max(gy * px_h // rows_wanted + 1, (gy + 1) * px_h // rows_wanted)
        ys = range(y0, y1, max(1, (y1 - y0) // 4))            # sample up to 4 pixel rows per cell
        line = []
        for gx in range(GRID_W):
            x0, x1 = gx * w // GRID_W, max(gx * w // GRID_W + 1, (gx + 1) * w // GRID_W)
            xs = range(x0, x1, max(1, (x1 - x0) // 4))
            r = g = bl = n = 0
            for y in ys:
                row = rows[y]
                for x in xs:
                    i = x * ch
                    if ctype == 2 or ctype == 6:
                        pr, pg, pb = row[i], row[i + 1], row[i + 2]
                        if ctype == 6:                        # see-through pixels sit on white
                            a = row[i + 3]
                            pr, pg, pb = (pr * a + 255 * (255 - a)) // 255, (pg * a + 255 * (255 - a)) // 255, (pb * a + 255 * (255 - a)) // 255
                    elif ctype == 3:
                        j = row[i] * 3
                        pr, pg, pb = (pal[j], pal[j + 1], pal[j + 2]) if pal and j + 2 < len(pal) else (0, 0, 0)
                    else:
                        pr = pg = pb = row[i]
                        if ctype == 4:
                            a = row[i + 1]
                            pr = pg = pb = (pr * a + 255 * (255 - a)) // 255
                    r += pr; g += pg; bl += pb; n += 1
            line.append((r // n, g // n, bl // n))
        out.append(line)
    return out


def compare(design_path, screen_path):
    d, s = read_png(design_path), read_png(screen_path)
    # bring both to the same width, then keep the part of the page both have (from the top)
    dh, sh = d[1] * GRID_W / d[0], s[1] * GRID_W / s[0]      # height in cells at the shared width
    rows_n = max(3, int(min(dh, sh)))
    gd = grid(d, rows_n, min(d[1], int(rows_n * d[0] / GRID_W)))
    gs = grid(s, rows_n, min(s[1], int(rows_n * s[0] / GRID_W)))
    same_by_row = [sum(1 for a, b in zip(ra, rb) if max(abs(a[0] - b[0]), abs(a[1] - b[1]), abs(a[2] - b[2])) <= TOL) for ra, rb in zip(gd, gs)]
    alike = 100.0 * sum(same_by_row) / (rows_n * GRID_W)
    third = rows_n // 3
    parts = {"top": same_by_row[:third], "middle": same_by_row[third:2 * third], "bottom": same_by_row[2 * third:]}
    thirds = {k: round(100.0 * sum(v) / (len(v) * GRID_W), 1) for k, v in parts.items() if v}
    return {"alike": round(alike, 1), "thirds": thirds, "lowest": min(thirds, key=thirds.get),
            "length_change_pct": round(100.0 * (sh - dh) / dh, 1)}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    as_json = "--json" in sys.argv
    least = 90.0
    if "--min" in sys.argv:
        try:
            least = float(sys.argv[sys.argv.index("--min") + 1])
        except (IndexError, ValueError):
            fail("--min needs a number")
    if len(args) != 2:
        fail("give the design image or folder, then the screen image or folder")
    design, screens = args
    if not os.path.exists(design) or not os.path.exists(screens):
        fail("a path given does not exist")
    if os.path.isdir(design) != os.path.isdir(screens):
        fail("give two images or two folders, not one of each")
    pairs, missing = [], []
    if os.path.isdir(screens):
        have = {f[:-4].lower(): os.path.join(design, f) for f in sorted(os.listdir(design)) if f.lower().endswith(".png")}
        for f in sorted(os.listdir(screens)):
            if f.lower().endswith(".png"):
                (pairs.append((f[:-4], have[f[:-4].lower()], os.path.join(screens, f))) if f[:-4].lower() in have else missing.append(f[:-4]))
        if not pairs and not missing:
            fail("the screens folder has no PNG images")
    else:
        pairs.append((os.path.basename(screens)[:-4] if screens.lower().endswith(".png") else os.path.basename(screens), design, screens))
    results, unread = [], []
    for name, dp, sp in pairs:
        try:
            r = compare(dp, sp)
        except (ValueError, OSError, zlib.error, struct.error) as e:
            unread.append({"screen": name, "why": str(e)})
            continue
        r["screen"] = name
        r["verdict"] = "close" if r["alike"] >= least and abs(r["length_change_pct"]) <= 10 else "look"
        results.append(r)
    if not results and (unread or not missing):
        fail("no pair could be read" + (f": {unread[0]['screen']} - {unread[0]['why']}" if unread else ""))
    look = [r for r in results if r["verdict"] == "look"]
    out = {"compared": len(results), "close": len(results) - len(look), "look": len(look), "min": least,
           "no_design_image": missing, "unread": unread, "results": results}
    if as_json:
        print(json.dumps(out))
    else:
        for r in results:
            where = f", lowest in the {r['lowest']} third ({r['thirds'][r['lowest']]}%)" if r["alike"] < least else ""
            length = f", page {abs(r['length_change_pct'])}% {'longer' if r['length_change_pct'] > 0 else 'shorter'} than the design" if abs(r["length_change_pct"]) >= 1 else ""
            print(f"{r['verdict'].upper():5} {r['screen']}: {r['alike']}% alike{where}{length}")
        for u in unread:
            print(f"UNREAD {u['screen']}: {u['why']}")
        for m in missing:
            print(f"BY EYE {m}: no design image of this name")
        print(f"design-check: {len(results)} compared, {len(results) - len(look)} close, {len(look)} look" + (f", {len(missing)} by eye" if missing else "") + (f", {len(unread)} unread" if unread else ""))
    sys.exit(1 if look or unread else 0)


if __name__ == "__main__":
    main()

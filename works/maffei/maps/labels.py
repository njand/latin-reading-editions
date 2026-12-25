"""Where the names of a map's places go: every position round each dot is measured, and the best set taken for the whole
map or close-up. Stdlib only; the map scripts load it.

A name should stand close to its own dot and nearer to it than to any other, off the other names and, if it can, off the
coastlines and the frames of the close-ups. It may cover a plain stretch of a voyage, but not an arrow, an end, a tight bend
or several voyages running together. All this is weighed, not forbidden: a name may stand further off with a line if that
costs less. Widths are read from the
book's own font. A position set by hand in a map's tables is one more candidate, slightly preferred; one named in PINS is kept."""
import math
import random
import re
import struct

LEAD = 1.08         # line spacing of two-line names, in font sizes (map_base.py's)
ASC, DESC = 0.68, 0.20      # a name's height above and depth below the baseline, in font sizes
DOT = 3.4
FONTS = {}


def font_widths(path):
    """The advance width of every character of an OpenType font, in ems."""
    if path in FONTS:
        return FONTS[path]
    b = open(path, "rb").read(); tables = {}
    for i in range(struct.unpack(">H", b[4:6])[0]):
        tag, _, off, _ = struct.unpack(">4sIII", b[12 + 16 * i:28 + 16 * i]); tables[tag] = off
    em = struct.unpack(">H", b[tables[b"head"] + 18:tables[b"head"] + 20])[0]
    n = struct.unpack(">H", b[tables[b"hhea"] + 34:tables[b"hhea"] + 36])[0]; h = tables[b"hmtx"]
    adv = [struct.unpack(">H", b[h + 4 * i:h + 4 * i + 2])[0] for i in range(n)]
    cm = tables[b"cmap"]; glyph = {}
    for i in range(struct.unpack(">H", b[cm + 2:cm + 4])[0]):
        at = cm + struct.unpack(">HHI", b[cm + 4 + 8 * i:cm + 12 + 8 * i])[2]; kind = struct.unpack(">H", b[at:at + 2])[0]
        if kind == 4:
            k = struct.unpack(">H", b[at + 6:at + 8])[0] // 2; col = lambda j: struct.unpack(f">{k}H", b[at + 14 + 2 * k * j + (2 if j else 0):at + 14 + 2 * k * (j + 1) + (2 if j else 0)])
            ends, starts, deltas, ranges = col(0), col(1), col(2), col(3); base = at + 16 + 6 * k
            for j in range(k):
                for c in range(starts[j], min(ends[j], 0xFFFE) + 1):
                    if ranges[j]:
                        p = base + 2 * j + ranges[j] + 2 * (c - starts[j]); g = struct.unpack(">H", b[p:p + 2])[0]; g = (g + deltas[j]) & 0xFFFF if g else 0
                    else:
                        g = (c + deltas[j]) & 0xFFFF
                    if g:
                        glyph.setdefault(c, g)
        elif kind == 12:
            for j in range(struct.unpack(">I", b[at + 12:at + 16])[0]):
                a, z, g = struct.unpack(">III", b[at + 16 + 12 * j:at + 28 + 12 * j])
                for c in range(a, z + 1):
                    glyph.setdefault(c, g + c - a)
    FONTS[path] = {chr(c): adv[min(g, n - 1)] / em for c, g in glyph.items()}
    return FONTS[path]


def width(text, size, folder, italic=True, spacing=0.0, adjust=1.03):
    w = font_widths(f"{folder}/EBGaramond-{'Italic' if italic else 'Regular'}.otf")
    return max(sum(w.get(c, 0.5) for c in t) * size * adjust + len(t) * spacing for t in text.split("\n"))


def segments(d):
    """The line pieces of an SVG path made of M and L."""
    out = []
    for part in d.split("M")[1:]:
        P = [(float(a), float(b)) for a, b in re.findall(r"(-?[\d.]+)[ ,](-?[\d.]+)", part)]
        out += list(zip(P, P[1:])) + ([(P[-1], P[0])] if "Z" in part.upper() and len(P) > 2 else [])
    return out


def clipped(a, b, box):
    """The length of the piece a-b inside a box."""
    x0, y0, x1, y1 = box; dx, dy = b[0] - a[0], b[1] - a[1]; t0, t1 = 0.0, 1.0
    for p, q in ((-dx, a[0] - x0), (dx, x1 - a[0]), (-dy, a[1] - y0), (dy, y1 - a[1])):
        if p == 0:
            if q < 0:
                return 0.0
        elif p < 0:
            t0 = max(t0, q / p)
        else:
            t1 = min(t1, q / p)
    return max(t1 - t0, 0) * math.hypot(dx, dy)


class Grid:
    """Line pieces by square, so that a box looks only at those near it."""
    def __init__(self, pieces, cell=24.0):
        self.cell, self.at = cell, {}
        for s in pieces:
            (ax, ay), (bx, by) = s
            for i in range(int(min(ax, bx) // cell), int(max(ax, bx) // cell) + 1):
                for j in range(int(min(ay, by) // cell), int(max(ay, by) // cell) + 1):
                    self.at.setdefault((i, j), []).append(s)

    def near(self, box):
        c, seen = self.cell, set()
        for i in range(int(box[0] // c), int(box[2] // c) + 1):
            for j in range(int(box[1] // c), int(box[3] // c) + 1):
                seen.update(self.at.get((i, j), ()))
        return seen

    def length(self, box, pad=0.0):
        box = (box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad)
        return sum(clipped(a, b, box) for a, b in self.near(box))


def gap(p, box):
    return math.hypot(max(box[0] - p[0], 0, p[0] - box[2]), max(box[1] - p[1], 0, p[1] - box[3]))


def meet(a, b, pad=0.0):
    return a[0] < b[2] + pad and b[0] < a[2] + pad and a[1] < b[3] + pad and b[1] < a[3] + pad


def crossing(a, b, c, d):
    s = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return s(a, b, c) * s(a, b, d) < 0 and s(c, d, a) * s(c, d, b) < 0


def dot_to_line(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy or 1)))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def span(a, b):
    return min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])


def rows(text, tx, ty, a, size, folder):
    out = []
    for k, t in enumerate(text.split("\n")):
        w = width(t, size, folder); x0 = tx if a == "start" else tx - w if a == "end" else tx - w / 2; y = ty + k * LEAD * size
        out.append((x0, y - ASC * size, x0 + w, y + DESC * size * (0.35 if not set(t) & set("gjpqyQ,()") else 1)))
    return out


def around(boxes):
    return min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)


def line_of(x, y, box):
    """The line drawn from a dot to a name (map_base.py's line_to_box)."""
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2; dx, dy = cx - x, cy - y; d = math.hypot(dx, dy) or 1
    f = max(min((box[0] - x) / dx, (box[2] - x) / dx) if dx else 0, min((box[1] - y) / dy, (box[3] - y) / dy) if dy else 0)
    return (x + dx * 4.6 / d, y + dy * 4.6 / d), (x + dx * max(f - 3 / d, 0), y + dy * max(f - 3 / d, 0))


def positions(x, y, size, text, folder):
    """(cost of the direction, tx, ty, anchor, with a line)."""
    n = text.count("\n"); w = width(text, size, folder); high = (ASC + 0.07 + LEAD * n) * size; top = ASC * size
    out = []
    for g, extra in ((6.8, 0), (8.2, 0.7), (10.0, 2.0)):
        for c in (0, -2.5, 2.5, -5, 5, -7.5, 7.5, -10, 10) + ((-13, 13, -16, 16) if n else ()):
            ty = y + c - high / 2 + top; far = 0.35 * abs(c) + extra
            out += [(far, x + g, ty, "start", False), (1.5 + far, x - g, ty, "end", False)]
        for f in (0, -0.18, 0.18, -0.34, 0.34):
            side = 5 * abs(f) + extra
            out += [(3 + side, x + f * w, y - g + 0.5 - high + top, "middle", False), (4 + side, x + f * w, y + g - 0.5 + top, "middle", False)]
    for D in (16, 20, 25, 32, 42, 54):
        for k in range(24):
            t = math.pi * k / 12; dx, dy = math.cos(t), math.sin(t)
            reach = min(w / 2 / abs(dx) if abs(dx) > 1e-6 else 1e9, high / 2 / abs(dy) if abs(dy) > 1e-6 else 1e9)
            cx, cy = x + dx * (D + reach), y + dy * (D + reach); a = "start" if dx > 0.35 else "end" if dx < -0.35 else "middle"
            out.append((12 + 0.42 * D, cx - w / 2 if a == "start" else cx + w / 2 if a == "end" else cx, cy - high / 2 + top, a, True))
    return out


def place(space, items, lines, fixed, pins, coast, frames, own_lines, arrows, folder, overlap, report):
    """{name: (tx, ty, anchor, with a line)} for items [(name, x, y, size, text, _)]; adds them to space, and to report what is not solved."""
    dots = []
    for kind, name, polys in space.items:
        if kind == "mark":
            P = [p for q in polys for p in q]; dots.append((name, (min(p[0] for p in P) + max(p[0] for p in P)) / 2, (min(p[1] for p in P) + max(p[1] for p in P)) / 2))
    walls = [(k, n, q) for k, n, qs in space.items if k not in ("mark", "frame") for q in qs]
    if space.bounds:      # only the coast that is seen
        X0, Y0, X1, Y1 = space.bounds; coast = [s for s in coast if max(s[0][0], s[1][0]) > X0 and min(s[0][0], s[1][0]) < X1 and max(s[0][1], s[1][1]) > Y0 and min(s[0][1], s[1][1]) < Y1]
    shore, edges = Grid(coast), Grid(frames + own_lines); course = Grid([(tuple(a[:2]), tuple(b[:2])) for P in lines for a, b in zip(P, P[1:])])
    square = lambda b, p=0.0: [(b[0] - p, b[1] - p), (b[2] + p, b[1] - p), (b[2] + p, b[3] + p), (b[0] - p, b[3] + p)]

    def detail(boxes):
        """What a name would hide of the voyages: arrows, ends, bends, and lines that run together."""
        c = 0
        for b in boxes:
            b = (b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2); inside = lambda p: b[0] <= p[0] <= b[2] and b[1] <= p[1] <= b[3]; seen = 0
            c += 22 * sum(inside(p) for p in arrows)
            for P, at in tracks:
                near = [k for i in range(int(b[0] // 24), int(b[2] // 24) + 1) for j in range(int(b[1] // 24), int(b[3] // 24) + 1) for k in at.get((i, j), ())]
                if not near:
                    continue
                Q = [P[k] for k in sorted(near) if inside(P[k])]; seen += bool(Q)
                c += 22 * (inside(P[0]) + inside(P[-1]))
                if len(Q) > 2:
                    turns = [math.atan2(q[1] - p[1], q[0] - p[0]) for p, q in zip(Q, Q[1:]) if q != p]
                    bend = sum(abs((v - u + math.pi) % (2 * math.pi) - math.pi) for u, v in zip(turns, turns[1:])); c += 16 if bend > 0.7 else 0
            c += 14 * max(seen - 1, 0)
        return c

    tracks = []
    for P in lines:
        at = {}
        for k, p in enumerate(P):
            at.setdefault((int(p[0] // 24), int(p[1] // 24)), []).append(k)
        if P:
            tracks.append(([tuple(p[:2]) for p in P], at))
    options = []
    for name, x, y, size, text, _ in items:
        cand, lowest = [], 1e9; tries = positions(x, y, size, text, folder)
        if name in fixed:
            dx, dy, a, lead = fixed[name]; tries.append((-300 if name in pins else 10 if lead else 1, x + dx, y + dy, a, lead))
        for base, tx, ty, a, lead in tries:
            boxes = rows(text, tx, ty, a, size, folder); B = around(boxes); cost, why = base, []
            if cand and cost > lowest + 330:
                continue
            if space.bounds and not (B[0] > space.bounds[0] + 2 and B[1] > space.bounds[1] + 2 and B[2] < space.bounds[2] - 2 and B[3] < space.bounds[3] - 2):
                cost += 300; why.append("outside the frame")
            for k, n, q in walls:
                if any(overlap(square(b, 1.5), q) for b in boxes):
                    cost += 250; why.append(f"over {k} {n}")
            sea = sum(shore.length(b, 0.6) for b in boxes); way = sum(course.length(b, 1.8) for b in boxes); rim = sum(edges.length(b) for b in boxes)
            if sea > 1:
                cost += 9 + 1.6 * sea; why.append(f"coast {sea:.0f}")
            if way > 1:
                cost += 6 + 0.5 * way; lost = detail(boxes) if cost < lowest + 90 else 90      # a plain stretch may be covered
                if lost:
                    cost += lost; why.append(f"voyage, with detail {lost:.0f}")
            if rim > 1:
                cost += 6 + 0.6 * rim; why.append(f"frame {rim:.0f}")
            own = min(gap((x, y), b) for b in boxes)
            if own > 10.6 and not lead:
                cost += 60; why.append("far, without a line")
            line = line_of(x, y, B) if lead else None
            for n, px, py in dots:
                if n == name or abs(px - x) + abs(py - y) < 0.5:
                    continue
                near = min(gap((px, py), b) for b in boxes)
                if near < DOT + 1:
                    cost += 120; why.append(f"on the dot of {n}")
                elif not lead and near < own + 1:
                    cost += 28; why.append(f"nearer to {n}")
                elif not lead and near < own + 4:
                    cost += 8
                elif lead and near < 8:
                    cost += 14; why.append(f"line, but close to {n}")
                if line and dot_to_line((px, py), *line) < DOT + 1.5:
                    cost += 70; why.append(f"line over the dot of {n}")
            # a name should not be carried over the water to another shore
            u, w_ = line if line else ((x, y), (min(max(x, B[0]), B[2]), min(max(y, B[1]), B[3])))
            d = math.hypot(w_[0] - u[0], w_[1] - u[1])
            if d > 3:
                if not line:
                    u = (u[0] + (w_[0] - u[0]) * 3 / d, u[1] + (w_[1] - u[1]) * 3 / d)
                over = sum(crossing(u, w_, *s) for s in shore.near(span(u, w_))); cost += 4 * over + (16 if over > 1 else 0)
            if line:      # a line that runs along a shore cannot be seen
                spots = [(line[0][0] + (line[1][0] - line[0][0]) * k / 9, line[0][1] + (line[1][1] - line[0][1]) * k / 9) for k in range(1, 10)]
                hid = sum(shore.length((p[0] - 2, p[1] - 2, p[0] + 2, p[1] + 2)) > 0 for p in spots)
                if hid > 3:
                    cost += 5 * (hid - 2); why.append(f"line hidden by the coast {hid}/9")
                cost += 45 * sum(crossing(*line, *s) for s in edges.near(span(*line)) if s in own_lines)
                cost += sum(60 for k, n, q in walls if any(crossing(*line, q[i], q[i - 1]) for i in range(len(q))))
                cost += 3 * (sum(crossing(*line, *s) for s in course.near(span(*line))) if lines else 0)
            lowest = min(lowest, cost); cand.append((cost, tx, ty, a, lead, boxes, line, why))
        cand.sort(key=lambda c: c[0]); options.append(cand[:90])

    def clash(p, q):
        c = 0
        for a in p[5]:
            for b in q[5]:
                if meet(a, b, 1.0):
                    c += 250
                elif meet(a, b, 4.5) and a[0] < b[2] and b[0] < a[2]:     # one above the other
                    c += 4 if p[7] or q[7] else 12 - 1.5 * max(b[1] - a[3], a[1] - b[3])
                elif meet(a, b, 7) and a[1] < b[3] and b[1] < a[3]:       # side by side, as if one name
                    c += 9
        for u, v in ((p, q), (q, p)):
            if u[6] and any(crossing(*u[6], (b[0], b[1]), (b[2], b[3])) or crossing(*u[6], (b[0], b[3]), (b[2], b[1])) for b in v[5]):
                c += 80
        return c + (60 if p[6] and q[6] and crossing(*p[6], *q[6]) else 0)

    n = len(items); reach = [around([b for c in o for b in c[5]]) for o in options]; pals = [[j for j in range(n) if j != i and meet(reach[i], reach[j], 6)] for i in range(n)]
    memo = {}

    def pair(i, a, j, b):
        key = (i, a, j, b) if i < j else (j, b, i, a)
        if key not in memo:
            memo[key] = clash(options[key[0]][key[1]], options[key[2]][key[3]])
        return memo[key]

    total = lambda pick: sum(options[i][pick[i]][0] for i in range(n)) + sum(pair(i, pick[i], j, pick[j]) for i in range(n) for j in pals[i] if j > i)
    best, rnd = None, random.Random(7)
    for start in range(14):
        pick = [0] * n if start == 0 else [rnd.randrange(min(len(options[i]), 6)) for i in range(n)]
        for _ in range(12):
            moved = False; order = list(range(n)); rnd.shuffle(order)
            for i in order:
                k = min(range(len(options[i])), key=lambda c: options[i][c][0] + sum(pair(i, c, j, pick[j]) for j in pals[i]) if options[i][c][0] < options[i][0][0] + 330 else 1e9)
                if k != pick[i] and options[i][k][0] + sum(pair(i, k, j, pick[j]) for j in pals[i]) < options[i][pick[i]][0] + sum(pair(i, pick[i], j, pick[j]) for j in pals[i]) - 1e-9:
                    pick[i] = k; moved = True
            if not moved:
                break
        t = total(pick)
        if best is None or t < best[0]:
            best = (t, pick)
    res = {}
    for i, (name, x, y, size, text, _) in enumerate(items):
        c = options[i][best[1][i]]; res[name] = c[1:5]; space.add("place", name, [square(b) for b in c[5]])
        near = [items[j][0] for j in pals[i] if pair(i, best[1][i], j, best[1][j]) >= 60]
        why = c[7] + [f"meets {', '.join(near)}"] * bool(near)
        if why:
            report.append(f"{name.replace(chr(10), ' ')}: {'; '.join(why)}")
    return res

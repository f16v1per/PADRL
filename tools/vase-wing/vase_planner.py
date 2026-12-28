"""Rib planner for vase_convert.py: decides where to cut slits so each layer prints as one line.

It finds holes itself, starts every new wall at 45 degrees so nothing begins in mid-air, and
checks each layer. If a layer cannot be drawn as one line, it raises Refuse with the reason.
"""
import math

import numpy as np
import shapely
from shapely import affinity
from shapely.geometry import LineString, Polygon, box
from shapely.ops import unary_union

DEFAULTS = {
    "rib_angle_1": 45.0,      # degrees from vertical, leaning toward one edge. 0 runs straight along the span
    "rib_angle_2": -45.0,     # degrees from vertical, second set of ribs
    "rib_spacing_1": 25.0,    # mm between ribs of the first set, measured along the chord. 0 turns the set off
    "rib_spacing_2": 25.0,    # mm between ribs of the second set
    "lightening_holes": True, # leave ribs open between crossings
    "slit_width": 0.11,       # mm. The two lines of a rib sit this far apart
    "rib_strip": 2.0,         # mm of rib kept along the skin beside the lightening holes
    "bridge_islands": True,   # tie a wing that splits into pieces together with a double line you cut off later
}
MIN_THICK = 3.0
MAX_BRIDGE = 10.0         # mm a tie or wall may span over air
MAX_ANGLE = 60.0          # steeper ribs would overhang too far from one layer to the next


class Refuse(Exception):
    """The wing cannot be printed as one line. The message is shown to the user."""


class NoLine(Refuse):
    """Some layers failed. Joining the holes to the other skin may still work."""


# ------------------------------------------------------------------ geometry helpers
def parts(g, min_area=0.0):
    return [p for p in getattr(g, "geoms", [g]) if p.geom_type == "Polygon" and not p.is_empty and p.area > min_area]


def fill(g):
    return unary_union([Polygon(p.exterior) for p in parts(g)])


def column(g, x):
    """Intervals of a shape along the vertical line at x, lowest first."""
    c = g.intersection(LineString([(x, -1e4), (x, 1e4)]))
    out = [(q.bounds[1], q.bounds[3]) for q in getattr(c, "geoms", [c]) if q.geom_type == "LineString" and not q.is_empty]
    return sorted(out)


def slice_mesh(V, T, zs):
    """Cross-sections of a closed triangle mesh, following shared edges so loops always close."""
    _, first, inv = np.unique(np.round(V, 5), axis=0, return_index=True, return_inverse=True)
    V, T = V[first], inv.reshape(-1)[T]
    T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]
    tz = V[:, 2][T]
    lo, hi = tz.min(1), tz.max(1)
    out, n = [], len(V)
    for z in zs:
        z = z + 1.3e-6
        t = T[(lo < z) & (hi > z)]
        if not len(t):
            out.append(Polygon())
            continue
        up = V[:, 2][t] > z
        lone = np.where(up.sum(1) == 1, up.argmax(1), (~up).argmax(1))
        r = np.arange(len(t))
        a, b, c = t[r, lone], t[r, (lone + 1) % 3], t[r, (lone + 2) % 3]

        def cross(p, q):
            f = ((z - V[p, 2]) / (V[q, 2] - V[p, 2]))[:, None]
            return V[p, :2] + f * (V[q, :2] - V[p, :2]), np.minimum(p, q) * n + np.maximum(p, q)

        P1, k1 = cross(a, b)
        P2, k2 = cross(a, c)
        k1, k2 = k1.tolist(), k2.tolist()
        link, pt = {}, {}
        for i in range(len(t)):
            link.setdefault(k1[i], []).append((k2[i], i))
            link.setdefault(k2[i], []).append((k1[i], i))
            pt[k1[i]], pt[k2[i]] = P1[i], P2[i]
        used, loops = set(), []
        for start in link:
            loop, k = [], start
            while True:
                nxt = next(((j, i) for j, i in link[k] if i not in used), None)
                if nxt is None:
                    break
                used.add(nxt[1])
                loop.append(pt[k])
                k = nxt[0]
            if len(loop) > 2:
                if k != start:
                    raise Refuse(f"The wing's mesh is not closed near {z:.1f} mm. Repair the model first.")
                loops.append(Polygon(loop).buffer(0))
        g = Polygon()
        for p in sorted(loops, key=lambda p: -p.area):
            g = g.symmetric_difference(p)
        out.append(g)
    return out


# ------------------------------------------------------------------ the planner
def plan(S, zs, lw, cfg, rec=None):
    """S: solid cross-section per layer, zs: heights. Returns the slit layers and a report.

    rec: optional dict that receives every cut and added strip, so vase_convert.py can build a solid."""
    try:
        return _plan(S, zs, lw, cfg, None, rec)
    except NoLine as first:
        try:
            return _plan(S, zs, lw, cfg, first.turn + 180, rec)
        except Refuse:
            raise first


def _chord_angle(S):
    """Turn that lays the chord along x, with the skin that the holes sit closest to underneath."""
    ref = S[len(S) // 2]
    if ref.is_empty:
        raise Refuse("No material found halfway up. Is this one solid wing panel?")
    q = np.array(fill(ref).minimum_rotated_rectangle.exterior.coords)
    e = max((q[1] - q[0], q[2] - q[1]), key=np.linalg.norm)
    ang = (math.degrees(math.atan2(e[1], e[0])) + 90) % 180 - 90
    below, above = 1e9, 1e9
    for s in S[::4]:
        for p in parts(affinity.rotate(s, -ang, origin=(0, 0)), 1.0):
            for h in p.interiors:
                h = Polygon(h)
                x = (h.bounds[0] + h.bounds[2]) / 2
                a, b = column(h, x), column(Polygon(p.exterior), x)
                if h.area > 0.5 and a and b:
                    below, above = min(below, a[0][0] - b[0][0]), min(above, b[-1][1] - a[-1][1])
    return ang if below <= above else ang + 180


def _plan(S, zs, lw, cfg, turn, rec=None):
    n, note = len(S), []
    zs = np.asarray(zs, float)
    dz = np.diff(zs, prepend=zs[0] - (zs[1] - zs[0]))
    slit, stub = float(cfg["slit_width"]), float(cfg["rib_strip"])
    sets = []
    for j in ("1", "2"):
        a, p = float(cfg["rib_angle_" + j]), float(cfg["rib_spacing_" + j])
        if p == 0:
            continue
        if p < 5:
            raise Refuse(f"rib_spacing_{j} must be 0 (off) or at least 5 mm.")
        if abs(a) > MAX_ANGLE:
            raise Refuse(f"rib_angle_{j} must be between -{MAX_ANGLE:.0f} and {MAX_ANGLE:.0f} degrees, or the ribs would print over air.")
        sets.append((math.tan(math.radians(a)), p))
    gap = lw * 1.55                                  # solid left between slits: room for two overlapping lines
    hs = slit / 2
    S = [unary_union(parts(s, 0.05)) for s in S]

    # work in a frame with the chord along x
    ang = _chord_angle(S) if turn is None else turn
    S = [affinity.rotate(s, -ang, origin=(0, 0)) for s in S]
    b = fill(S[n // 2]).bounds
    if (b[2] - b[0]) < 2 * (b[3] - b[1]):
        raise Refuse("This does not look like a wing standing on end. Rotate it so the span points up.")

    # layers that split into pieces
    pieces = [len(parts(s, 1.0)) for s in S]
    S = [unary_union(parts(s, 1.0)) if k > 1 else s for s, k in zip(S, pieces)]
    split, gaps, untied = None, [], list(S)
    if max(pieces) > 1:
        split = next(i for i, k in enumerate(pieces) if k > 1)
        where = f"From {zs[split]:.1f} mm up, the wing splits into {pieces[split]} separate pieces, which one line cannot print."
        if split == 0:
            raise Refuse(where + " Try standing it on its other end.")
        if not cfg["bridge_islands"]:
            raise Refuse(where + " Turn on bridge_islands to tie them together.")
        last = next((i for i in range(split, n) if pieces[i] < 2), n)      # where the pieces join again, if they do
        if max(pieces[last:], default=1) > 1:
            raise Refuse(where + " It splits more than once along the span, which this version cannot tie together.")
        ps = sorted(parts(S[split]), key=lambda p: p.bounds[0])
        gaps = [(p.bounds[2], r.bounds[0]) for p, r in zip(ps, ps[1:])]
        near2 = [shapely.shortest_line(p, r) for p, r in zip(ps, ps[1:])]
        if last < n and max(s.length for s in near2) > MAX_BRIDGE:
            raise Refuse(where + f" They join again at {zs[last]:.1f} mm, so a wide wall there would start in mid-air. Try its other end.")
        short = all(s.length <= MAX_BRIDGE for s in near2)
        if short:                                     # the shortest straight tie, the same on every layer
            ties = []
            for s in near2:
                (ax, ay), (bx, by) = s.coords[0], s.coords[-1]
                ux, uy = (bx - ax) / s.length, (by - ay) / s.length
                ties.append(LineString([(ax - ux, ay - uy), (bx + ux, by + uy)]).buffer(gap / 2, cap_style=2))
            for i in range(split, last):
                S[i] = unary_union([S[i]] + ties)
            length = sum(s.length for s in near2)
        else:                                         # too wide to bridge: lie on the skin, which has a wall under it
            if any(g1 <= g0 for g0, g1 in gaps):
                raise Refuse(where + " They overlap along the chord, so they cannot be tied along the skin.")
            whole = fill(S[split - 1])
            ends = [gaps[0][0] - 1, gaps[-1][1] + 1]

            def skin_band(sign):
                b = whole.difference(affinity.translate(whole, 0, sign * gap))
                b = b.intersection(box(ends[0] - 1, -1e4, ends[1] + 1, 1e4))
                return max(parts(b), key=lambda p: p.area)
            k, sign = min((skin_band(q).length, q) for q in (1, -1))       # the shorter of the two skins
            band, at = skin_band(sign), 0 if sign > 0 else -1
            back = int(np.searchsorted(zs, zs[split - 1] - 5))             # follow the skin as it moves with height
            old = fill(S[back])
            edge = (lambda g, x: column(g, x)[0][0]) if sign > 0 else (lambda g, x: column(g, x)[-1][1])
            rate = [(edge(whole, x) - edge(old, x)) / (zs[split - 1] - zs[back]) for x in ends]
            tilt = (rate[1] - rate[0]) / (ends[1] - ends[0])
            for i in range(split, last):
                ps = sorted(parts(S[i]), key=lambda p: p.bounds[0])
                if len(ps) != len(gaps) + 1:
                    raise Refuse(where + " The number of pieces changes higher up, which this version cannot tie together.")
                up = zs[i] - zs[split - 1]
                moved = affinity.affine_transform(band, [1, 0, tilt * up, 1, 0, (rate[0] - tilt * ends[0]) * up])
                S[i] = unary_union([S[i]] + [moved.intersection(box(p.bounds[2] - 0.8, -1e4, q.bounds[0] + 0.8, 1e4)) for p, q in zip(ps, ps[1:])])
            length = k / 2 - 4
        note.append(f"CUT OFF AFTER PRINTING: a double line about {length:.0f} mm long ties the pieces together from "
                    f"{zs[split]:.1f} mm to {zs[last - 1]:.1f} mm, " + ("straight across the gap." if short else "along the skin."))

    F = [fill(s) for s in S]
    room = [f.buffer(-gap) for f in F]
    U = [unary_union([Polygon(r) for p in parts(s) for r in p.interiors if Polygon(r).area > 0.02]) for s in S]
    U0 = list(U)
    # blind holes: taper both ends at 45 degrees, so tubes and pockets never start in mid-air
    for order, step in ((range(n - 2, -1, -1), 1), (range(1, n), -1)):
        for i in order:
            j = i + step
            if U[j].is_empty:
                continue
            d = dz[max(i, j)]
            seat = U[j].buffer(-d, join_style=2)
            if seat.is_empty or U[i].covers(seat):
                continue
            seat = seat.intersection(room[i]).difference(U[i].buffer(1e-4))
            seat = [p for p in parts(seat, 0.01)]
            if seat:
                U[i] = unary_union([U[i]] + [p.buffer(2e-4) for p in seat])
    comps = [parts(u, 0.01) for u in U]

    # follow each hole down the wing
    side = [[] for _ in S]
    tracks, live = [], []
    for i in range(n - 1, -1, -1):
        free, nxt = set(range(len(comps[i]))), []
        for t in sorted(live, key=lambda t: -len(t["at"])):
            prev = comps[i + 1][t["at"][i + 1]]
            best = max(((prev.intersection(comps[i][k]).area, k) for k in free), default=(0, None))
            if best[0] > 0:
                t["at"][i] = best[1]
                free.discard(best[1])
                nxt.append(t)
        for k in free:
            t = {"at": {i: k}, "x": {}}
            tracks.append(t)
            nxt.append(t)
        live = nxt
    for t in tracks:
        x = None
        for i in sorted(t["at"], reverse=True):
            x0, _, x1, _ = comps[i][t["at"][i]].bounds
            c, m = (x0 + x1) / 2, min(1.0, (x1 - x0) / 3)
            x = c if x is None else x + float(np.clip(c - x, -0.9 * dz[i], 0.9 * dz[i]))
            x = min(max(x, x0 + m), x1 - m)
            t["x"][i] = x
    keep = []
    for t in tracks:                                  # slots that start just inside an edge open sideways
        ids = sorted(t["at"])
        i1, i0 = ids[-1], ids[0]
        edge = False
        for i, j in ((i1, i1 + 1), (i0, i0 - 1)):
            if 0 <= j < n and len(ids) <= 12:
                p = comps[i][t["at"][i]]
                edge = edge or p.difference(F[j]).area > 0.2 * p.area
        if edge:
            for i in ids:
                x0, y0, x1, y1 = comps[i][t["at"][i]].bounds
                fx0, _, fx1, _ = F[i].bounds
                m = 0.05 * (y1 - y0)
                side[i].append(box(fx0 - 1, y0 + m, x1 - 0.01, y1 - m) if x0 - fx0 < fx1 - x1 else box(x0 + 0.01, y0 + m, fx1 + 1, y1 - m))
        else:
            keep.append(t)
    tracks = sorted(keep, key=lambda t: -len(t["at"]))

    # join every hole to the lower skin, and brace it toward the upper skin
    low, web = [[] for _ in S], [[] for _ in S]
    joined = [set() for _ in S]
    slits = {}                                        # (kind, number) -> [(layer, x, y from, y to)]

    def add_low(i, x, top, name, own=None):
        c = column(F[i], x)
        if not c:
            return
        y0 = c[0][0] - 1
        for k in joined[i]:                           # start from a hole that is already joined
            if k != own:
                for a in column(comps[i][k], x):
                    if a[0] < top:
                        y0 = max(y0, a[1] - 0.02)
        if top - y0 > 0.02:
            r = box(x - hs, y0, x + hs, top)
            low[i].append(r)
            slits.setdefault(("join", name), []).append((i, x, y0, top))
            for k, p in enumerate(comps[i]):
                if k not in joined[i] and p.intersects(r):
                    joined[i].add(k)

    for name, t in enumerate(tracks):
        ids = sorted(t["at"])
        i0 = ids[0]
        for i in ids:
            k, x = t["at"][i], t["x"][i]
            col = column(comps[i][k], x)
            if not col:
                continue
            if k not in joined[i]:
                add_low(i, x, col[0][0] + 0.03, name, k)
            ins = [column(room[i], q) for q in (x - hs, x + hs)]          # clearance square to the skin, which may slope
            up = min(q[-1][1] for q in ins) if all(ins) else -1e9
            up = min(up, zs[i] - zs[i0] + col[-1][1]) if i0 > 0 else up
            for j, p in enumerate(comps[i]):
                if j != k:
                    up = min([up] + [a[0] - gap for a in column(p, x) if a[0] > col[-1][1]])
            if up > col[-1][1] + 0.3 and comps[i][k].bounds[2] - comps[i][k].bounds[0] > 3 * 1.0:
                web[i].append(box(x - hs, col[-1][1] - 0.03, x + hs, up))
                slits.setdefault(("web", name), []).append((i, x, col[-1][1] - 0.03, up))
        if i0 > 0:                                    # the joining slit grows up from the skin first
            x = t["x"][i0]
            col, sk = column(comps[i0][t["at"][i0]], x), column(F[i0], x)
            if col and sk:
                reach = col[0][0] - sk[0][0]
                for i in range(i0 - 1, -1, -1):
                    grow = reach - (zs[i0] - zs[i])
                    c = column(F[i], x)
                    if grow < 0.3 or not c:
                        break
                    add_low(i, x, c[0][0] + grow, name)

    # ribs
    near = [unary_union([U[i], fill(F[i].buffer(1, join_style=2).buffer(-1, join_style=2)).difference(F[i]).buffer(-0.04).buffer(0.04)] + side[i]).buffer(gap, quad_segs=4) for i in range(n)]
    near_up = [unary_union([near[i]] + [r.buffer(gap, quad_segs=2) for r in low[i] + web[i]]) for i in range(n)]
    for g in S + F + near + near_up:
        shapely.prepare(g)
    ribs = [[] for _ in S]
    xs = np.array([f.bounds for f in F])
    x_min, x_max = xs[:, 0].min(), xs[:, 2].max()

    ids_ = [0]

    def rib(xf, opened, i_from=0, i_to=n):
        ids_[0] += 1
        dl = du = 0.0
        for i in range(i_from, i_to):
            x = xf(zs[i])
            nl = nu = 0.0
            if xs[i, 0] + 1.5 < x < xs[i, 2] - 1.5:
                c = column(F[i], x)
                if c and c[-1][1] - c[0][0] >= MIN_THICK and min(q[1] - q[0] for q in c) > gap:
                    y0, y1 = c[0][0], c[-1][1]
                    mid = (y0 + y1) / 2
                    top, bot = min(mid - gap / 2, c[0][1] - gap), max(mid + gap / 2, c[-1][0] + gap)
                    for a in column(near[i], x):
                        if a[1] > y0:
                            top = min(top, a[0])
                    for a in column(near_up[i], x):
                        if a[0] < y1:
                            bot = max(bot, a[1])
                    nl, nu = max(0.0, top - y0), max(0.0, y1 - bot)
                    cut = opened(zs[i])
                    nl, nu = min(nl, max(stub, nl - cut)), min(nu, max(stub, nu - cut))
                    if i > i_from or i_from > 0:
                        nl, nu = min(nl, dl + dz[i]), min(nu, du + dz[i])
                    if nl > 0.25:
                        ribs[i].append((ids_[0], x, y0, nl))
                    if nu > 0.25:
                        ribs[i].append((-ids_[0], x, y1, nu))
            dl, du = nl, nu

    span = zs[-1]
    for s, (lean, p) in enumerate(sets):
        other = sets[1 - s] if len(sets) == 2 else None
        if other and abs(other[0] - lean) < 0.05:
            other = None                              # parallel sets never cross

        def make(c):
            line = lambda z: c + lean * z

            def opened(z):                            # distance up or down to the nearest crossing
                if not other or not cfg["lightening_holes"]:
                    return 0.0
                d = (line(z) - other[0] * z + other[1] / 2) % other[1] - other[1] / 2
                return max(0.0, abs(d / (lean - other[0])) - 1.5)
            rib(line, opened)

        reach = [0.0, lean * span]
        for k in range(math.floor((x_min - max(reach)) / p), math.ceil((x_max - min(reach)) / p) + 1):
            make(k * p)
    if split:                                         # carry the walls and floor where the wing splits
        i_from = int(np.searchsorted(zs, zs[split] - 11))
        for g0, g1 in gaps:
            for x in [g0 - lw / 2, g1 + lw / 2] + list(np.arange(g0 + 6, g1 - 4, 6)):
                rib(lambda z: x, lambda z: 0.0, i_from, split)

    # cut, then check that the nozzle can really follow each layer in one line
    out, dropped, bad, specks = [], [], [], []

    def one_line(g):
        e = [p for p in parts(g.buffer(-lw / 2 - 0.005, join_style=2), 1e-3)]
        return len(e) == 1 and not e[0].interiors

    limit = {}
    for i in range(n):
        todo = []
        for k, x, y, d in ribs[i]:
            if k in limit:
                limit[k] += dz[i]
                if limit[k] >= d:
                    del limit[k]
                else:
                    d = limit[k]
            todo.append((k, box(x - hs, y - 1, x + hs, y + d) if k > 0 else box(x - hs, y - d, x + hs, y + 1)))
        base = S[i].difference(unary_union([U[i]] + side[i] + low[i] + web[i]))
        e = sorted(parts(base.buffer(-lw / 2 - 0.005, join_style=2)), key=lambda p: -p.area)
        if len(e) > 1 and sum(p.area for p in e[1:]) < 1.5:       # specks too small to print
            base = base.intersection(e[0].buffer(lw / 2 + 0.01, join_style=2))
            specks.append(i)
        g = base.difference(unary_union([q for _, q in todo])) if todo else base
        used = todo
        if not one_line(g):
            g, used = base, []                        # keep what fits: add ribs back one at a time
            for k, q in todo:
                h = g.difference(q)
                if one_line(h):
                    g = h
                    used.append((k, q))
                else:
                    dropped.append(k)
                    limit[k] = 0.0
            if not one_line(g):
                bad.append(i)
        for k, q in used:
            slits.setdefault(("rib", k), []).append((i, (q.bounds[0] + q.bounds[2]) / 2, q.bounds[1], q.bounds[3]))
        out.append(max(parts(g), key=lambda p: p.area) if parts(g) else g)
    if bad:
        zb = zs[bad]
        err = NoLine(f"{len(bad)} layers cannot be drawn as one line, from {zb.min():.1f} mm to {zb.max():.1f} mm. "
                     "A wall there is probably thinner than two printed lines.")
        err.turn = ang
        raise err
    if specks:
        note.append(f"Specks too small to print were trimmed in {len(specks)} layers, near " + ", ".join(sorted({f"{zs[i]:.0f}" for i in specks}, key=float)[:8]) + " mm.")
    if dropped:
        note.append(f"{len(set(dropped))} ribs have a small gap where they would have broken the line.")
    air, prev = [], None
    for i, g in enumerate(out):
        line = g.buffer(-lw / 2, join_style=2).boundary
        if prev is not None:
            loose = line.difference(prev.buffer(lw))
            m = max((q.length for q in getattr(loose, "geoms", [loose])), default=0)
            if m > 3:
                air.append((round(m, 1), round(float(zs[i]), 1)))
        prev = line
    if air:
        note.append("Walls that start over air (length mm, height mm): " + ", ".join(f"{m} at {z}" for m, z in sorted(air, reverse=True)[:8]))
    if rec is not None:
        rec.clear()
        rec.update(turn=ang, dz=dz, slits=slits, layers=out, split=split, section=S,
                   seats=[u.difference(v) for u, v in zip(U, U0)], sides=side,
                   ties=[a.difference(b) if a is not b else Polygon() for a, b in zip(S, untied)])
    note.insert(0, f"{n} layers, {len([t for t in tracks if len(t['at']) > 15])} holes or pockets followed, one line per layer.")
    return [affinity.rotate(g, ang, origin=(0, 0)) for g in out], note

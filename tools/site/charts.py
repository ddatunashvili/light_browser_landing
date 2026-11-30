# Inline-SVG charts for the measured data (no libraries). One accent for Light
# Browser, muted greys for the browsers it is compared with; legend always shown
# for >= 2 series, direct end labels, hover tooltips (app.js), table view beside.
from core import esc

# series colours by entity (never by rank): CSS custom properties so dark/light both work
COL = {"Light Browser": "var(--c-lb)", "Chrome": "var(--c-a)", "Google Chrome": "var(--c-a)", "Edge": "var(--c-b)",
       "Microsoft Edge": "var(--c-b)", "Playwright MCP": "var(--c-a)", "Claude in Chrome": "var(--c-b)"}

def legend(names):
    return '<ul class="ch-legend">' + "".join(f'<li><i style="background:{COL.get(n, "var(--c-a)")}"></i>{esc(n)}</li>' for n in names) + "</ul>"

def nice_max(v):
    """Smallest clean axis top >= v with 3-5 gridline steps."""
    import math
    mag = 10 ** math.floor(math.log10(v)) if v > 0 else 1
    for m in (mag / 10, mag / 5, mag / 4, mag / 2, mag, mag * 2, mag * 2.5, mag * 5, mag * 10):
        for st in (1, 2, 2.5, 5):
            step = st * m
            n = math.ceil(v / step - 1e-9)
            if 3 <= n <= 5: return n * step, step
    return v, v / 4

def line_chart(title, sub, xs, xlab, series, unit, fmtv=lambda v: f"{v:,}", label="", W=640, xtip=None):
    """Card with a wide SVG and a compact phone SVG (CSS shows one). xtip(x) words the x value in tooltips (plurals)."""
    wide = _line_svg(title, sub, xs, xlab, series, unit, fmtv, W, "lg", xtip)
    small = _line_svg(title, sub, xs, xlab, series, unit, fmtv, 360, "sm", xtip)
    return f'''<figure class="ch-card reveal">
  <figcaption><b>{esc(title)}</b><span>{esc(sub)}</span></figcaption>
  {legend([n for n, _ in series])}
  {wide}{small}
</figure>'''

def _line_svg(title, sub, xs, xlab, series, unit, fmtv, W, size, xtip=None):
    """series: [(name, [y per x])]. Equal-spaced x categories (e.g. 1/2/4/8 agents)."""
    H, L, R, T, B = (300 if W >= 600 else 280 if W >= 400 else 260), (52 if W >= 400 else 44), (150 if W >= 600 else 138 if W >= 400 else 112), 18, 40
    top = max(max(v for v in ys if v is not None) for _, ys in series)
    ymax, step = nice_max(top)
    pw, ph = W - L - R, H - T - B
    X = lambda i: L + (pw * i / (len(xs) - 1) if len(xs) > 1 else pw / 2)
    Y = lambda v: T + ph - ph * v / ymax
    grid = []
    t = 0
    while t <= ymax + 1e-9:
        y = Y(t)
        grid.append(f'<line x1="{L}" x2="{W-R}" y1="{y:.1f}" y2="{y:.1f}" class="g"/><text x="{L-10}" y="{y+4:.1f}" class="yt">{fmtv(t)}</text>')
        t += step
    xt = "".join(f'<text x="{X(i):.1f}" y="{H-B+22}" class="xt">{esc(str(x))}</text>' for i, x in enumerate(xs))
    lines, dots, labels = [], [], []
    ends = []
    for name, ys in series:
        c = COL.get(name, "var(--c-a)")
        pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(ys) if v is not None)
        cls = "ln me" if name == "Light Browser" else "ln"
        lines.append(f'<polyline points="{pts}" fill="none" stroke="{c}" class="{cls}"/>')
        for i, v in enumerate(ys):
            if v is None: continue
            tip = f"{name} · {xtip(xs[i]) if xtip else f'{xs[i]} {xlab}'}: {fmtv(v)} {unit}".strip()
            dots.append(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4.5" fill="{c}" class="dt"/>'
                        f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="14" class="hit" data-tip="{esc(tip)}" tabindex="0"><title>{esc(tip)}</title></circle>')
        ends.append([Y(ys[-1]), name, ys[-1]])
    ends.sort()
    last = -99
    for e in ends:                         # leader-free nudge: keep end labels >= 16px apart
        e[0] = max(e[0], last + 16); last = e[0]
    for y, name, v in ends:
        labels.append(f'<text x="{W-R+12}" y="{y+4:.1f}" class="el{" me" if name == "Light Browser" else ""}">{esc(name)} · {fmtv(v)}</text>')
    svg = (f'<svg viewBox="0 0 {W} {H}" class="chart {size}" role="img" aria-label="{esc(title + ". " + sub)}">'
           + "".join(grid) + f'<line x1="{L}" x2="{W-R}" y1="{T+ph}" y2="{T+ph}" class="ax"/>' + xt
           + f'<text x="{L + pw/2:.1f}" y="{H-4}" class="xl">{esc(xlab)}</text>'
           + "".join(lines) + "".join(dots) + "".join(labels) + "</svg>")
    return svg

def rel_bars(title, sub, rows, unit, note="", fmtv=lambda v: f"{v:,}"):
    """Horizontal bars for one comparison; rows: [(name, value)]; lowest wins callout computed by caller."""
    top = max(v for _, v in rows) or 1
    lis = []
    for name, v in rows:
        c = COL.get(name, "var(--c-a)")
        w = max(1.2, v / top * 100)
        tip = f"{name}: {fmtv(v)} {unit}"
        lis.append(f'<li{" class=\"me\"" if name == "Light Browser" else ""} data-tip="{esc(tip)}" tabindex="0"><span class="bn">{esc(name)}</span>'
                   f'<span class="bt"><i style="--w:{w:.1f}%;background:{c}"></i></span><b>{fmtv(v)} <small>{esc(unit)}</small></b></li>')
    n = f'<p class="ch-note">{note}</p>' if note else ""
    return f'''<figure class="bgrp ch-bars reveal"><figcaption><b>{esc(title)}</b><span>{esc(sub)}</span></figcaption><ul class="bars">{"".join(lis)}</ul>{n}</figure>'''

def tiles(items):
    """Stat tiles: [(value, label, compare)]"""
    return '<ul class="kpis">' + "".join(
        f'<li><b>{v}</b><span class="kl">{l}</span>{f"<span class=kc>{c}</span>" if c else ""}</li>' for v, l, c in items) + "</ul>"

def table_view(summary, html_table):
    return f'<details class="tview"><summary>{summary}</summary>{html_table}</details>'

def ru_n(n, one, few, many):
    """Russian plural: ru_n(2, "агент", "агента", "агентов") -> "2 агента"."""
    k = abs(int(n)) % 100
    w = many if 11 <= k <= 19 else one if k % 10 == 1 else few if 2 <= k % 10 <= 4 else many
    return f"{n} {w}"

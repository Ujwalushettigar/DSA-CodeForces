"""Local SVG components for the Codeforces README."""

from html import escape
from math import pi, sin, sqrt

CYAN, MINT, VIOLET = "#55e5ff", "#48e8b1", "#b59aff"
WHITE, MUTED, TRACK = "#f1f7ff", "#adbfda", "#253553"
RANKS = [
    (1200, "#b2bfd4"),
    (1400, MINT),
    (1600, "#39d7da"),
    (1900, "#729aff"),
    (2100, "#d993ff"),
    (2400, "#ffb153"),
]
ICONS = {
    "Arrays": "M2 6H22V18H2Z M9 6V18 M15 6V18",
    "Binary-Search": "M17 17L22 22 M18 10A8 8 0 1 0 2 10A8 8 0 1 0 18 10 M6 10H14 M10 6V14",
    "Bit-Manipulation": "M3 5H9V19H3Z M13 7L16 5V19 M13 19H19",
    "Brute-Force": "M3 3H21V21H3Z M3 9H21 M3 15H21 M9 3V21 M15 3V21",
    "Constructive-Algorithms": "M2 8L12 3L22 8L12 13Z M2 12L12 17L22 12 M2 16L12 21L22 16",
    "Dynamic-Programming": "M2 20V15H9V9H15V3H22 M3 9L9 3 M4 3H9V8",
    "Graphs": "M4 7L15 4L20 16L8 20Z M4 7L20 16 M8 20L15 4",
    "Greedy": "M2 19L9 12L13 16L22 5 M15 5H22V12",
    "Hashing-and-Maps": "M9 3L5 21 M19 3L15 21 M3 9H22 M2 15H21",
    "Implementation": "M7 6L1 12L7 18 M17 6L23 12L17 18 M14 3L10 21",
    "Math-and-Number-Theory": "M19 7V4H5L13 12L5 20H19V17",
    "Prefix-Sum": "M3 20V15H7V20Z M10 20V10H14V20Z M17 20V4H21V20Z",
    "Sets": "M16 12A7 7 0 1 0 2 12A7 7 0 1 0 16 12 M22 12A7 7 0 1 0 8 12A7 7 0 1 0 22 12",
    "Sliding-Window": "M1 8H23V16H1Z M7 4H17V20H7Z",
    "Sorting": "M2 5H12 M2 11H9 M2 17H6 M17 4V20 M12 15L17 20L22 15",
    "Stack-and-Queue": "M4 3V21H20V3 M8 16H16 M8 11H16 M8 6H16",
    "Strings": "M3 4H11L6 20 M1 20H10 M15 9H21L16 20H22",
    "Trees": "M9 2H15V8H9Z M12 8V12 M5 16V12H19V16 M2 16H8V22H2Z M16 16H22V22H16Z",
    "Two-Pointers": "M1 12H10L6 8 M10 12L6 16 M23 12H14L18 8 M14 12L18 16",
}


def label(x, y, value, size=16, color=WHITE, weight=500, anchor="start", mono=False):
    font = "Consolas,monospace" if mono else "Segoe UI,Arial,Liberation Sans,sans-serif"
    return (
        f'<text x="{x}" y="{y}" fill="{color}" font-family="{font}" '
        f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">'
        f"{escape(str(value))}</text>"
    )


def box(x, y, width, height, color, radius=3):
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" fill="{color}"/>'


def panel(width, height, title, content):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">
<title>{escape(title)}</title>
<defs>
  <linearGradient id="bg" x2="1" y2="1">
    <stop stop-color="#101f39"/><stop offset="1" stop-color="#080e20"/>
  </linearGradient>
</defs>
<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="16" fill="url(#bg)" stroke="#293d60" stroke-width="2"/>
{content}
</svg>
"""


def line(d, color=TRACK, width=2, attrs=""):
    return (
        f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
        f'stroke-linecap="round" stroke-linejoin="round" {attrs}/>'
    )


def dot(x, y, r, color, attrs=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" {attrs}/>'


def group(body, attrs):
    return f"<g {attrs}>{body}</g>"


def styles(css):
    # Base SVG attributes always describe a readable still frame.
    return (
        "<style>@media (prefers-reduced-motion:no-preference){@supports (animation-name:sample){"
        + css
        + "}}</style>"
    )


def signal(path, color, seconds, delay=0):
    return (
        f'<circle r="3" fill="{color}" class="signal" display="none">'
        f'<animateMotion path="{path}" dur="{seconds}s" begin="-{delay}s" '
        'repeatCount="indefinite"/></circle>'
    )


def hero():
    art = [
        """<defs>
<radialGradient id="nebula"><stop stop-color="#4054cd" stop-opacity=".55"/><stop offset="1" stop-color="#080e20" stop-opacity="0"/></radialGradient>
<radialGradient id="light"><stop stop-color="#48ddff" stop-opacity=".95"/><stop offset="1" stop-color="#3986ff" stop-opacity="0"/></radialGradient>
<linearGradient id="type" x1="0%" x2="125%"><stop stop-color="#ffffff"/><stop offset=".62" stop-color="#b0ebff"/><stop offset="1" stop-color="#889bff"/></linearGradient>
<pattern id="mesh" width="44" height="44" patternUnits="userSpaceOnUse"><path d="M44 0H0V44" stroke="#88bbff" opacity=".13" fill="none"/></pattern>
<clipPath id="bounds"><rect x="2" y="2" width="1076" height="336" rx="15"/></clipPath>
</defs>
<style>.signal{display:none}</style>""",
        styles("""
.signal{display:inline}
@keyframes tint{50%{stop-color:#b29aff}}
#type stop:last-child{animation:tint 10s ease-in-out infinite}
@keyframes grid{to{transform:translateX(44px)}}
@keyframes reveal{from{opacity:.45;transform:translateY(12px)}to{opacity:1;transform:translateY(0)}}
@keyframes scan{0%{opacity:0;transform:translateY(0)}20%,80%{opacity:.22}100%{opacity:0;transform:translateY(330px)}}
@keyframes link{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
@keyframes drift{50%{transform:translateY(-9px);opacity:.35}}
@keyframes orbit{to{transform:rotate(360deg)}}
.mesh{animation:grid 16s linear infinite}.scan{animation:scan 10s linear infinite}
.word{animation:reveal 1.3s ease-out}.edge{stroke-dasharray:1;animation:link 2.3s ease-out}
.dust{animation:drift 7s ease-in-out infinite}.orbit{transform-origin:852px 169px;animation:orbit 48s linear infinite}
"""),
        '<g clip-path="url(#bounds)">',
        dot(850, 160, 360, "url(#nebula)"),
        group(box(-44, 0, 1140, 340, "url(#mesh)"), 'class="mesh"'),
        line("M0 3H1080", CYAN, 1, 'class="scan" opacity="0"'),
    ]
    for i in range(44):
        art.append(
            dot(
                (i * 137 + 19) % 1080,
                (i * i * 11 + 48) % 340,
                1 + i % 3 * 0.4,
                CYAN if i % 3 else VIOLET,
                f'class="dust" opacity=".65" style="animation-delay:-{i % 7}s"',
            )
        )
    for r in (98, 145, 186):
        art.append(
            dot(
                852,
                169,
                r,
                "none",
                'stroke="#8d9eff" opacity=".45" stroke-dasharray="2 8 48 6" class="orbit"',
            )
        )
    nodes = [
        (654, 89),
        (744, 49),
        (723, 189),
        (789, 261),
        (852, 169),
        (898, 65),
        (972, 127),
        (947, 258),
        (1038, 211),
        (676, 301),
    ]
    for i, j in [
        (0, 1),
        (0, 2),
        (1, 2),
        (1, 4),
        (1, 5),
        (2, 4),
        (2, 3),
        (2, 9),
        (3, 9),
        (3, 4),
        (3, 7),
        (4, 5),
        (4, 6),
        (4, 7),
        (5, 6),
        (6, 7),
        (6, 8),
        (7, 8),
    ]:
        path = f"M{nodes[i][0]} {nodes[i][1]}L{nodes[j][0]} {nodes[j][1]}"
        art.append(
            line(path, CYAN if i % 2 else VIOLET, 1.6, 'class="edge" pathLength="1" opacity=".67"')
        )
    for route in [[0, 1, 4, 7, 8, 6, 5, 1, 0], [9, 2, 4, 6, 7, 3, 9], [5, 4, 3, 2, 1, 5]]:
        path = "M" + "L".join(f"{nodes[i][0]} {nodes[i][1]}" for i in route)
        art.append(signal(path, WHITE, len(route) * 1.15, route[0]))
    for i, (x, y) in enumerate(nodes):
        r = 15 if i == 4 else 6
        art.extend(
            [
                dot(x, y, r * 4, "url(#light)"),
                dot(x, y, r + 5, "#102751", f'stroke="{CYAN}"'),
                dot(x, y, r, WHITE if i == 4 else CYAN if i % 2 else VIOLET),
            ]
        )
    art.extend(
        [
            box(48, 53, 26, 4, CYAN),
            label(88, 62, "COMPETITIVE PROGRAMMING", 18, CYAN, 600, mono=True),
            ('<text class="word" x="44" y="166" font-family="Segoe UI,Arial,sans-serif" font-size="66" '
            'font-weight="800" textLength="578" lengthAdjust="spacingAndGlyphs" fill="url(#type)">'
            'DSA <tspan fill="#55e5ff">//</tspan> CODEFORCES</text>'),
            label(49, 228, "Ujwal Shettigar", 34, WHITE, 600),
            label(50, 285, "C++   /   Algorithms & data structures", 20, MUTED, mono=True),
            "</g>",
        ]
    )
    return panel(1080, 340, "DSA // CODEFORCES — Ujwal Shettigar", "".join(art))


def metric(slug, name, value, color, total):
    css = """@keyframes rim{to{stroke-dashoffset:-760}}
.rim{animation:rim 10s linear infinite}
@keyframes grow{from{stroke-dasharray:0 1}}
.ring{animation:grow 1.6s ease-out}
@keyframes count{from{transform:translateY(0)}to{transform:translateY(-600px)}}
.count{animation:count 1.2s steps(12,end);transform:translateY(-600px)}"""
    body = [
        styles(css),
        (f'<rect class="rim" style="filter:drop-shadow(0 0 3px {color})" x="2" y="2" width="278" height="108" rx="15" '
        f'fill="none" stroke="{color}" stroke-width="2" stroke-dasharray="95 665" opacity=".78"/>'),
        label(18, 31, name, 17, MUTED, 600),
    ]
    if slug == "problems":
        frames = "".join(
            label(17, 86 + 50 * i, round(value * i / 12), 42, color, 700, mono=True)
            for i in range(13)
        )
        body.extend(
            [
                '<clipPath id="slot"><rect x="10" y="47" width="175" height="50"/></clipPath>',
                group(
                    group(frames, 'class="count" transform="translate(0 -600)"'),
                    'clip-path="url(#slot)"',
                ),
            ]
        )
    else:
        body.append(label(17, 86, value, 42, color, 700, mono=True))
    if slug in ("graphs", "dp"):
        share = value / total if total else 0
        body.extend(
            [
                dot(235, 64, 28, "none", f'stroke="{TRACK}" stroke-width="5"'),
                dot(
                    235,
                    64,
                    28,
                    "none",
                    f'class="ring" transform="rotate(-90 235 64)" stroke="{color}" '
                    f'stroke-width="5" pathLength="1" stroke-dasharray="{share:.5f} 1"',
                ),
                label(235, 69, f"{share:.1%}", 13, WHITE, 600, "middle"),
            ]
        )
    else:
        icon = {
            "problems": "Implementation",
            "files": "Stack-and-Queue",
            "topics": "Graphs",
            "peak": "Greedy",
        }[slug]
        body.extend(
            [
                dot(235, 64, 29, "url(#bg)", f'stroke="{TRACK}" stroke-width="2"'),
                line(ICONS[icon], color, 1.8, 'transform="translate(218 47) scale(1.4)"'),
            ]
        )
    return panel(282, 112, f"{name}: {value}", "".join(body))


def growing(shape, origin, axis, delay=0):
    return group(
        shape, f'style="transform-origin:{origin};animation-delay:{delay}s" class="fill{axis}"'
    )


def fill_css(axis):
    return styles(
        f"@keyframes fill{{from{{transform:scale{axis}(0)}}}}"
        f".fill{axis}{{animation:fill 1.3s ease-out backwards}}"
    )


def constellation(counts):
    rows = (len(counts) + 1) // 2
    height = max(240, rows * 48 + 46)
    mid = height // 2
    body = [
        "<style>.signal{display:none}</style>",
        styles("""
.signal{display:inline}
@keyframes pulse{50%{opacity:.35}}
@keyframes turn{to{transform:rotate(360deg)}}
.halo{animation:pulse 6s ease-in-out infinite}
.orbit{animation:turn 34s linear infinite}"""),
    ]
    colors = [CYAN, VIOLET, MINT, "#80a5ff", "#f3abff"]
    peak = max(counts.values(), default=1)
    for r in [78, 125, 176, 216]:
        body.append(dot(450, mid, r, "none", 'stroke="#243b61" stroke-dasharray="3 9"'))
    for i, (topic, n) in enumerate(counts.items()):
        side = -1 if i < rows else 1
        y = 45 + 48 * (i % rows)
        x = 450 + side * round(156 + 76 * sin(pi * y / height))
        color = colors[i % len(colors)]
        path = f"M450 {mid}Q{450 + side * 91} {mid} {x} {y}"
        body.append(line(path, color, 1.3, 'opacity=".42"'))
        if i % 3 == 0:
            body.append(signal(path, color, 5 + i % 4, i * 1.3))
        r = round(5 + 14 * sqrt(n / peak), 2)
        body.extend(
            [
                dot(
                    x,
                    y,
                    r + 5,
                    color,
                    f'class="halo" opacity=".18" style="animation-delay:-{i % 6}s"',
                ),
                dot(x, y, r, color),
                dot(x, y, 3, "white"),
            ]
        )
        text = topic.replace("-", " ")
        body.append(
            label(
                x + side * 28,
                y + 6,
                text,
                min(18, 315 / len(text)),
                WHITE,
                600,
                "end" if side < 0 else "start",
            )
        )
    body.extend(
        [
            dot(450, mid, 57, "#0d1935", f'stroke="{CYAN}" stroke-width="2"'),
            group(
                group(
                    dot(0, 0, 65, "none", f'stroke="{VIOLET}" stroke-dasharray="40 12"')
                    + dot(0, -65, 5, WHITE),
                    'class="orbit"',
                ),
                f'transform="translate(450 {mid})"',
            ),
            label(450, mid + 10, "DSA", 32, WHITE, 700, "middle", True),
        ]
    )
    return panel(900, height, "Solution files by topic", "".join(body))


def timeline(history):
    start, end = history[0][0], history[-1][0]
    span = max(1, (end - start).days)
    points = [
        (round(55 + 740 * (day - start).days / span), round(182 - 121 * n / history[-1][1]))
        for day, n in history
    ]
    path = "M" + "L".join(f"{x} {y}" for x,y in points)
    body = [
        styles("""@keyframes draw{from{stroke-dashoffset:1}}
@keyframes bloom{from{opacity:0}}
.route{animation:draw 2.4s ease-out}.point{animation:bloom .5s backwards}"""),
        label(24, 30, "CUMULATIVE PROBLEM IDS", 16, MUTED, 600, mono=True),
    ]
    for y in [65, 105, 145, 185]:
        body.append(box(30, y, 790, 1, TRACK))
    body.append(line(path, CYAN, 3, 'pathLength="1" stroke-dasharray="1" class="route"'))
    last = -200
    for i, ((day, n), (x, y)) in enumerate(zip(history, points)):
        major = (x - last > 150 and x < 665) or i == len(history) - 1
        body.append(
            dot(
                x,
                y,
                6 if major else 3,
                VIOLET if major else CYAN,
                f'class="point" style="animation-delay:{(x - 55) / 360:.2f}s"',
            )
        )
        if major:
            last = x
            body.extend(
                [
                    label(x, y - 14, n, 21, WHITE, 700, "middle"),
                    label(x, 214, day.isoformat(), 15, MUTED, 600, "middle", True),
                ]
            )
    return panel(850, 235, "First appearance in local commit history", "".join(body))


def rating_color(rating):
    if not rating:
        return "#8193a8"
    return next((color for limit, color in RANKS if rating < limit), "#ff7988")


def card(topic, count, total, color):
    name = topic.replace("-", " ")
    icon = ICONS.get(topic, ICONS["Implementation"])
    share = count / total if total else 0
    body = [
        fill_css("X"),
        box(14, 13, 38, 38, TRACK, 10),
        (f'<path transform="translate(21 20)" d="{icon}" fill="none" stroke="{color}" '
        'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'),
        label(62, 38, name, min(17, 330 / len(name)), WHITE, 600),
        label(16, 84, count, 29, color, 700),
        label(266, 82, f"{share:.1%} of catalog", 14, MUTED, 500, "end"),
        box(16, 97, 250, 6, TRACK),
        growing(box(16, 97, round(250 * share, 2), 6, color), "16px 97px", "X"),
    ]
    return panel(282, 118, f"{name} | {count} of {total}", "".join(body))


def histogram(bins, ratings):
    # Keep a common scale across panels, including when they wrap on mobile.
    width = 426
    step = 64
    body = [fill_css("Y"), label(22, 30, "PROBLEMS BY RATING", 15, MUTED, 600, mono=True)]
    peak = max(bins.values(), default=1)
    for y in (60, 110, 160, 210):
        body.append(box(20, y, width - 40, 1, TRACK))
    for i, rating in enumerate(ratings):
        x = (width - step * len(ratings)) // 2 + step * i + step // 2
        n = bins[rating]
        height = max(3, round(n * 150 / peak))
        body.extend(
            [
                growing(
                    box(x - 16, 210 - height, 32, height, rating_color(rating))
                    + group(
                        box(x - 16, 210 - height, 32, 1.5, WHITE),
                        f'style="filter:drop-shadow(0 0 3px {rating_color(rating)})"',
                    ),
                    "0px 210px",
                    "Y",
                    i * 0.09,
                ),
                label(x, 201 - height, n, 16, WHITE, 700, "middle"),
                label(x, 235, rating or "N/A", 15, MUTED, 600, "middle", True),
            ]
        )
    return panel(width, 254, "Problem count by Codeforces rating", "".join(body))


def distribution(rows, offset, peak, height):
    body = [fill_css("X")]
    for i, (topic, count) in enumerate(rows):
        y = 30 + 35 * i
        name = topic.replace("-", " ")
        body.extend(
            [
                label(16, y, f"{offset + i + 1:02}", 13, MUTED, mono=True),
                label(45, y, name, min(16, 326 / len(name))),
                box(243, y - 10, 135, 9, TRACK),
                growing(
                    box(
                        243, y - 10, round(135 * count / peak, 2), 9, CYAN if not offset else VIOLET
                    ),
                    "243px 0px",
                    "X",
                    i * 0.05,
                ),
                label(409, y, count, 16, WHITE, 700, "end"),
            ]
        )
    return panel(426, height, "Topics by unique problem count", "".join(body))

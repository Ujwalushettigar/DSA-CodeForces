"""Organize Codeforces C++ files and rebuild the Markdown catalog."""
import argparse
from collections import Counter, defaultdict
from html import escape
import json
import os
from pathlib import Path
import re
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / "problems.json"
API = "https://codeforces.com/api/problemset.problems?lang=en"
ID = re.compile(r"(\d+)([A-Z]+\d*)(?=$|[-_ ])", re.I)
TOPICS = {
    "dp": "Dynamic-Programming", "binary search": "Binary-Search",
    "two pointers": "Two-Pointers", "bitmasks": "Bit-Manipulation",
    "hashing": "Hashing-and-Maps", "number theory": "Math-and-Number-Theory",
    "math": "Math-and-Number-Theory", "sortings": "Sorting",
    "data structures": "Data-Structures", "brute force": "Brute-Force",
    "constructive algorithms": "Constructive-Algorithms",
    "strings": "Strings", "graphs": "Graphs", "trees": "Trees",
    "greedy": "Greedy", "implementation": "Implementation",
}


def fetch(ids, catalog):
    try:
        with urlopen(API, timeout=25) as response:
            data = json.load(response)
        if data["status"] != "OK":
            raise ValueError(data.get("comment", "API error"))
        updates = {}
        for item in data["result"]["problems"]:
            key = str(item.get("contestId")) + item["index"]
            if key not in ids:
                continue
            tags = item["tags"]
            topic = catalog.get(key, {}).get("topic")
            if not topic:
                topic = next((v for k, v in TOPICS.items() if k in tags), "Uncategorized")
                print(f"Review suggested topic for {key}: {topic}")
            updates[key] = dict(name=item["name"], rating=item.get("rating"),
                                tags=tags, topic=topic)
        catalog.update(updates)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"Cannot retrieve metadata ({error}). Using cached entries.")


def filename(key, name):
    words = re.findall(r"[A-Za-z0-9]+", name.replace("+", " Plus "))
    return key + "-" + "-".join(w[:1].upper() + w[1:] for w in words or ["Problem"])


ASSETS = Path("assets/readme")
PROFILE = "https://codeforces.com/profile/UjwalShettigar"
CYAN, MINT, VIOLET = "#55e5ff", "#48e8b1", "#b59aff"
WHITE, MUTED, TRACK = "#f1f7ff", "#adbfda", "#253553"
RANKS = [(1200, "#b2bfd4"), (1400, MINT), (1600, "#39d7da"),
         (1900, "#729aff"), (2100, "#d993ff"), (2400, "#ffb153")]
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
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{font}" '
            f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">'
            f'{escape(str(value))}</text>')


def box(x, y, width, height, color, radius=3):
    return (f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
            f'rx="{radius}" fill="{color}"/>')


def panel(width, height, title, content):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">
<title>{escape(title)}</title>
<defs>
  <linearGradient id="bg" x2="1" y2="1">
    <stop stop-color="#101f39"/><stop offset="1" stop-color="#080e20"/>
  </linearGradient>
</defs>
<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="16" fill="url(#bg)" stroke="#293d60" stroke-width="2"/>
{content}
</svg>
"""


def hero():
    # Project a weighted route onto a lattice of raised tiles.
    art = ["""<style>
@media (prefers-reduced-motion: no-preference) {
  @keyframes trace { from { stroke-dashoffset: 420; } to { stroke-dashoffset: 0; } }
  .trace { stroke-dasharray: 420; animation: trace 1.6s ease-out; }
}
</style>
<defs>
<radialGradient id="halo"><stop stop-color="#6443d5" stop-opacity=".44"/><stop offset="1" stop-color="#5530ca" stop-opacity="0"/></radialGradient>
<linearGradient id="tile" x2="1" y2="1"><stop stop-color="#384b99"/><stop offset="1" stop-color="#101d42"/></linearGradient>
<pattern id="grid" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="1" fill="#5474a2" opacity=".33"/></pattern>
</defs>
<rect x="3" y="3" width="1074" height="294" rx="15" fill="url(#grid)"/>
<ellipse cx="833" cy="144" rx="245" ry="145" fill="url(#halo)"/>"""]
    route = [(0, 3), (1, 3), (1, 2), (2, 2), (3, 2), (3, 1), (4, 1)]
    nodes = {}
    for i in range(5):
        for j in range(5):
            x, y = 833 + 45*(i-j), 97 + 22*(i+j)
            lift = 18 + route.index((i, j))*9 if (i, j) in route else 6 + (i*7+j*11) % 27
            edge = CYAN if (i, j) in route else "#5967b9"
            nodes[i, j] = (x, y-lift)
            art.append(f'<g transform="translate({x} {y-lift})" stroke="{edge}">'
                       f'<path fill="#13204c" d="M-41 0v{lift}l41 20 41 -20v-{lift}Z"/>'
                       f'<path fill="#0a142f" d="M0 20v{lift}l41 -20v-{lift}Z"/>'
                       '<path fill="url(#tile)" d="M-41 0L0 -20 41 0 0 20Z"/></g>')
    points = " ".join("%d,%d" % nodes[p] for p in route)
    for width, opacity in [(13, .16), (4, 1)]:
        art.append(f'<polyline class="trace" points="{points}" fill="none" stroke="{CYAN}" '
                   f'stroke-width="{width}" opacity="{opacity}" stroke-linejoin="round"/>')
    for p in route:
        x, y = nodes[p]
        art.append(f'<circle cx="{x}" cy="{y}" r="6" fill="white"/>')
    for p, name, color in [(route[0], "A", VIOLET), (route[-1], "B", MINT)]:
        x, y = nodes[p]
        art.append(f'<path d="M{x} {y}v-42" stroke="{color}" stroke-dasharray="4 3"/>'
                   f'<circle cx="{x}" cy="{y-52}" r="16" fill="{color}"/>')
        art.append(label(x, y-46, name, 18, "#081229", 700, "middle", True))
    art.extend([box(52, 53, 30, 4, MINT),
                label(96, 62, "COMPETITIVE PROGRAMMING", 19, CYAN, 600, mono=True),
                label(48, 150, "DSA-CodeForces", 68, WHITE, 700),
                label(52, 208, "Ujwal Shettigar", 32, WHITE, 600),
                label(53, 252, "C++   /   Algorithms & data structures", 20, MUTED, mono=True)])
    return panel(1080, 300, "DSA-CodeForces | Ujwal Shettigar", "\n".join(art))


def rating_color(rating):
    if not rating:
        return "#8193a8"
    return next((color for limit, color in RANKS if rating < limit), "#ff7988")


def card(topic, count, total, color):
    name = topic.replace("-", " ")
    icon = ICONS.get(topic, ICONS["Implementation"])
    share = count / total if total else 0
    body = [box(14, 13, 38, 38, TRACK, 10),
            f'<path transform="translate(21 20)" d="{icon}" fill="none" stroke="{color}" '
            'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
            label(62, 38, name, min(17, 330/len(name)), WHITE, 600),
            label(16, 84, count, 29, color, 700),
            label(266, 82, f"{share:.1%} of catalog", 14, MUTED, 500, "end"),
            box(16, 97, 250, 6, TRACK), box(16, 97, round(250*share, 2), 6, color)]
    return panel(282, 118, f"{name} | {count} of {total}", "".join(body))


def histogram(bins, ratings):
    # Keep a common scale across panels, including when they wrap on mobile.
    width = 426
    step = 64
    body = [label(22, 30, "PROBLEMS BY RATING", 15, MUTED, 600, mono=True)]
    peak = max(bins.values(), default=1)
    for y in (60, 110, 160, 210):
        body.append(box(20, y, width-40, 1, TRACK))
    for i, rating in enumerate(ratings):
        x = (width - step*len(ratings))//2 + step*i + step//2
        n = bins[rating]
        height = max(3, round(n*150/peak))
        body.extend([box(x-16, 210-height, 32, height, rating_color(rating)),
                     label(x, 201-height, n, 16, WHITE, 700, "middle"),
                     label(x, 235, rating or "N/A", 15, MUTED, 600, "middle", True)])
    return panel(width, 254, "Problem count by Codeforces rating", "".join(body))


def distribution(rows, offset, peak, height):
    body = []
    for i, (topic, count) in enumerate(rows):
        y = 30 + 35*i
        name = topic.replace("-", " ")
        body.extend([label(16, y, f"{offset+i+1:02}", 13, MUTED, mono=True),
                     label(45, y, name, min(16, 326/len(name))),
                     box(243, y-10, 135, 9, TRACK),
                     box(243, y-10, round(135*count/peak, 2), 9, CYAN if not offset else VIOLET),
                     label(409, y, count, 16, WHITE, 700, "end")])
    return panel(426, height, "Topics by unique problem count", "".join(body))


def readme(groups, catalog):
    directory = ROOT / ASSETS
    directory.mkdir(parents=True, exist_ok=True)

    written = set()

    def graphic(name, svg, alt, target=None, width=None):
        path = ASSETS / (name + ".svg")
        if path not in written:
            (ROOT / path).write_text(svg, encoding="utf-8")
            written.add(path)
        size = f' width="{width}"' if width else ""
        img = f'<img src="{path.as_posix()}" alt="{escape(alt)}"{size}>'
        return f'<a href="{target}">{img}</a>' if target else img

    def gallery(images):
        return '<p align="center">\n' + "\n".join(images) + "\n</p>"

    def url(key):
        contest, index = ID.fullmatch(key).groups()
        return f"https://codeforces.com/problemset/problem/{contest}/{index}"

    def title(key):
        return escape(catalog[key].get("name") or key).replace("|", "&#124;")

    def sources(key):
        paths = sorted(paths_by_id[key], key=lambda p: (len(p.name), p.name))
        return " · ".join(f"[C++{'' if i == 1 else ' v'+str(i)}]({p.as_posix()})"
                          for i, p in enumerate(paths, 1))

    paths_by_id = {key: paths for entries in groups.values() for key, paths in entries.items()}
    total = len(paths_by_id)
    ratings = {key: catalog[key].get("rating") or None for key in paths_by_id}
    bins = Counter(ratings.values())
    topics = {topic: len(entries) for topic, entries in sorted(groups.items())}
    stats = [
        ("problems", "Unique problems", total, CYAN, "#problem-catalog"),
        ("files", "Solution files", sum(map(len, paths_by_id.values())), VIOLET, "#problem-catalog"),
        ("topics", "DSA topics", len(topics), MINT, "#topic-explorer"),
        ("peak", "Highest rating", max(filter(None, bins), default="—"), CYAN, "#difficulty"),
        ("graphs", "Graphs", topics.get("Graphs", 0), VIOLET, "#topic-graphs"),
        ("dp", "Dynamic programming", topics.get("Dynamic-Programming", 0), MINT, "#topic-dynamic-programming"),
    ]
    cards = []
    for slug, name, value, color, link in stats:
        if link.startswith("#topic-") and not value:
            link = "#topic-explorer"
        body = (box(18, 20, 4, 64, color) + label(36, 36, name, 18, MUTED, 600)
                + label(35, 82, value, 42, color, 700, mono=True)
                + f'<path d="M244 37l15 -15m-13 0h13v13" stroke="{color}" stroke-width="2" fill="none"/>')
        alt = f"{name}: {value}"
        cards.append(graphic("stat-"+slug, panel(282, 104, alt, body), alt, link))

    featured = {
        "5C": "Track unmatched brackets with a stack of indices.",
        "2296A": "Use XOR to carry a flip state across two bit strings.",
        "455A": "Choose between adjacent values with a frequency-based DP.",
        "520B": "Search for the shortest sequence of operations with BFS.",
        "1829E": "Sum connected lake cells with a depth-first flood fill.",
    }
    picks = [k for k in featured if k in paths_by_id]
    nav = [("Statistics", "#statistics"), ("Topic explorer", "#topic-explorer")]
    if picks:
        nav.append(("Featured problems", "#featured-problems"))
    nav.extend([("Problem catalog", "#problem-catalog"), ("Codeforces profile", PROFILE)])
    links = " · ".join(f'<a href="{target}">{name}</a>' for name, target in nav)
    lines = ["<!-- Generated by organize.py -->", "",
             graphic("hero", hero(), "DSA-CodeForces by Ujwal Shettigar", width="100%"), "",
             f'<p align="center">{links}</p>', "",
             "## Statistics", "", gallery(cards), "",
             "Each problem ID counts once. The highest rating refers to a stored problem. "
             "Judge verdicts are unverified.", "", "### Difficulty", ""]
    ordered = sorted(bins, key=lambda r: r or float('inf'))
    histograms = []
    summaries = []
    for i in range(0, len(ordered), 6):
        chunk = ordered[i:i+6]
        alt = " · ".join(f"{r or 'Unrated'}: {bins[r]}" for r in chunk)
        summaries.append(alt)
        histograms.append(graphic("difficulty" if not i else f"difficulty-{i//6+1}",
                                  histogram(bins, chunk), alt))
    summary = " · ".join(summaries) or "No problems yet"
    lines.extend([gallery(histograms), "",
                  "<details><summary>View rating counts as text</summary>", "", summary, "", "</details>", "",
                  "### Topic distribution", ""])
    ranked = sorted(topics.items(), key=lambda item: -item[1])
    half = (len(ranked)+1)//2
    charts = []
    for offset in range(0, len(ranked), half or 1):
        rows = ranked[offset:offset+half]
        alt = ", ".join(f"{t}: {n}" for t, n in rows)
        charts.append(graphic(f"distribution-{len(charts)+1}",
                              distribution(rows, offset, ranked[0][1], half*35+15), alt))
    lines.extend([gallery(charts), "", "## Topic explorer", "",
                  "Choose a topic to jump to its catalog. Each bar shows its share of unique problems.", ""])
    tiles = []
    for i, (topic, n) in enumerate(topics.items()):
        color = (CYAN, VIOLET, MINT)[i % 3]
        tiles.append(graphic("topic-"+topic.lower(), card(topic, n, total, color),
                             f"{topic.replace('-', ' ')}: {n} of {total}", "#topic-"+topic.lower()))
    lines.extend([gallery(tiles), ""])
    if picks:
        lines.extend(["## Featured problems", "", "| Problem | Rating | Technique | Source |",
                      "| --- | ---: | --- | --- |"])
        for key in picks:
            lines.append(f"| [{key} · {title(key)}]({url(key)}) | {ratings[key] or '—'} | "
                         f"{featured[key]} | {sources(key)} |")
        lines.append("")
    lines.extend(["## Problem catalog", "",
                  f"Expand a topic to browse its solutions. IDs open Codeforces. Ratings and tags come from "
                  f"the [Codeforces API]({API}). A dash indicates unavailable data.", ""])
    for topic, count in topics.items():
        lines.extend([f'<a name="topic-{topic.lower()}"></a>', "",
                      f"<details><summary><strong>{topic.replace('-', ' ')}</strong> · "
                      f"{count} problem{'s' if count != 1 else ''}</summary>", "",
                      "| ID | Problem | Rating | Codeforces tags | Source |",
                      "| --- | --- | ---: | --- | --- |"])
        for key in sorted(groups[topic], key=lambda k: (int(ID.match(k)[1]), k)):
            rating = ratings[key]
            indicator = "—"
            if rating:
                color = rating_color(rating)
                dot = (f'<svg xmlns="http://www.w3.org/2000/svg" width="12" height="12">'
                       f'<circle cx="6" cy="6" r="5" fill="{color}"/></svg>\n')
                indicator = graphic("rating-"+color[1:], dot, "") + f" {rating}"
            tags = ", ".join(catalog[key].get("tags") or []) or "—"
            lines.append(f"| [{key}]({url(key)}) | {title(key)} | {indicator} | {tags} | {sources(key)} |")
        lines.extend(["", "[Topic explorer](#topic-explorer) · [Statistics](#statistics)", "", "</details>", ""])
    lines.extend(["## Adding solutions", "",
                  "Save a file such as `455A.cpp` or `123A1.cpp` in the repository root. "
                  "Use Python 3.9+ with the standard library.", "",
                  "```powershell", "py organize.py --dry-run", "py organize.py", "```", "",
                  "Review the suggested topic in [problems.json](problems.json). "
                  "Edit it and rerun [organize.py](organize.py) to move a problem. "
                  "Extra versions receive numbered suffixes. Unknown IDs stay in place. "
                  "Use `--refresh` to update cached metadata. The organizer regenerates "
                  "this README and its [SVG graphics](assets/readme/)."])
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()
    catalog = json.loads(CACHE.read_text(encoding="utf-8"))
    files = {}
    for path in sorted(ROOT.rglob("*.cpp")):
        rel = path.relative_to(ROOT)
        if path.is_symlink() or any(p.startswith(".") or p == "build" for p in rel.parts):
            continue
        match = ID.match(path.stem)
        if match:
            files[rel] = match[0].upper()
        else:
            print("Unrecognized filename:", rel)
    ids = set(files.values())
    missing = ids - catalog.keys()
    if args.refresh or missing:
        fetch(ids if args.refresh else missing, catalog)

    groups = defaultdict(lambda: defaultdict(list))
    reserved = set()
    moves = []
    for src, key in files.items():
        if key not in catalog:
            print("No metadata, skipping", src)
            continue
        topic = catalog[key]["topic"]
        if not re.fullmatch("[A-Za-z0-9]+(-[A-Za-z0-9]+)*", topic) or (ROOT / topic).resolve().parent != ROOT:
            raise ValueError(f"Unsafe topic: {topic}")
        stem = filename(key, catalog[key]["name"])
        dest = Path(topic) / (stem + ".cpp")
        number = 1
        while dest != src and (os.path.lexists(ROOT / dest) or dest in reserved):
            number += 1
            dest = Path(topic) / f"{stem}-v{number}.cpp"
        reserved.add(dest)
        groups[topic][key].append(dest)
        if src != dest:
            moves.append((src, dest))
            print(src, "->", dest)
    print(f"{len(moves)} moves, {len(reserved)} indexed sources")
    if args.dry_run:
        return
    for src, dest in moves:
        target = ROOT / dest
        target.parent.mkdir(exist_ok=True)
        if os.path.lexists(target):
            raise FileExistsError(target)
        (ROOT / src).rename(target)
    CACHE.write_text(json.dumps(catalog, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    (ROOT / "README.md").write_text(readme(groups, catalog), encoding="utf-8")


if __name__ == "__main__":
    main()

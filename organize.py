"""Organize Codeforces C++ files and rebuild the Markdown catalog."""
import argparse
import json
import os
import re
import subprocess
from collections import Counter, defaultdict
from datetime import date
from html import escape
from pathlib import Path
from urllib.request import urlopen

from algorithms import examples
from dashboard import (
    CYAN,
    MINT,
    VIOLET,
    card,
    constellation,
    distribution,
    hero,
    histogram,
    metric,
    rating_color,
    timeline,
)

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
def history_for(keys):
    """Read local author dates without touching the index or accessing remotes."""
    try:
        result = subprocess.run(
            ["git", "--no-optional-locks", "log", "--format=@%as", "--name-only",
             "--no-renames", "--no-ext-diff", "--", "*.cpp"],
            cwd=ROOT, capture_output=True, check=True, timeout=12,
            encoding="utf-8", errors="replace",
            env={**os.environ, "GIT_NO_LAZY_FETCH": "1"})
    except (OSError, subprocess.SubprocessError):
        return []
    first = {}
    day = None
    for row in result.stdout.splitlines():
        if re.fullmatch(r"@\d{4}-\d{2}-\d{2}", row):
            day = date.fromisoformat(row[1:])
        elif day and row.endswith(".cpp"):
            match = ID.match(Path(row).stem)
            if match and match[0].upper() in keys:
                key = match[0].upper()
                first[key] = min(first.get(key, day), day)
    count = 0
    history = []
    for day, n in sorted(Counter(first.values()).items()):
        count += n
        history.append((day,count))
    return history


def update(path, content):
    if not path.exists() or path.read_text(encoding="utf-8") != content:
        path.write_text(content, encoding="utf-8")


def readme(groups, catalog):
    directory = ROOT / ASSETS
    directory.mkdir(parents=True, exist_ok=True)

    written = set()

    def graphic(name, svg, alt, target=None, width=None):
        path = ASSETS / (name + ".svg")
        if path not in written:
            update(ROOT / path, svg)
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
        ("peak", "Peak problem rating", max(filter(None, bins), default="—"), CYAN, "#difficulty"),
        ("graphs", "Graphs", topics.get("Graphs", 0), VIOLET, "#topic-graphs"),
        ("dp", "Dynamic programming", topics.get("Dynamic-Programming", 0), MINT, "#topic-dynamic-programming"),
    ]
    cards = []
    for slug, name, value, color, link in stats:
        if link.startswith("#topic-") and not value:
            link = "#topic-explorer"
        alt = f"{name}: {value}"
        cards.append(graphic("stat-"+slug, metric(slug, name, value, color, total), alt, link))

    featured = {
        "5C": "Track unmatched brackets with a stack of indices.",
        "2296A": "Use XOR to carry a flip state across two bit strings.",
        "455A": "Choose between adjacent values with a frequency-based DP.",
        "520B": "Search for the shortest sequence of operations with BFS.",
        "1829E": "Sum connected lake cells with a depth-first flood fill.",
    }
    picks = [k for k in featured if k in paths_by_id]
    nav = [("Statistics", "#statistics"), ("Topic explorer", "#topic-explorer")]
    demos = [graphic("demo-"+slug, svg, alt, folder+"/")
             for slug, folder, alt, svg in examples(topics)]
    history = history_for(paths_by_id)
    if demos:
        nav.insert(0, ("Algorithms", "#algorithms-in-motion"))
    if len(history) > 1:
        nav.append(("Timeline", "#timeline"))
    if picks:
        nav.append(("Featured problems", "#featured-problems"))
    nav.extend([("Problem catalog", "#problem-catalog"), ("Codeforces profile", PROFILE)])
    links = " · ".join(f'<a href="{target}">{name}</a>' for name, target in nav)
    lines = ["<!-- Generated by organize.py -->", "",
             graphic("hero", hero(), "DSA // CODEFORCES by Ujwal Shettigar", width="100%"), "",
             f'<p align="center">{links}</p>', ""]
    if demos:
        lines.extend(["## Algorithms in motion", "",
                      "Select a diagram to open its C++ folder. Each animation traces a small example.", "",
                      gallery(demos), ""])
    lines.extend(["## Statistics", "", gallery(cards), "",
             ("Each problem ID counts once. The highest rating refers to a stored problem. "
             "Judge verdicts are unverified."), "", "### Difficulty", ""])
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
    lines.extend([gallery(charts), "", "## Topic explorer", ""])
    file_counts = {topic: sum(map(len, entries.values())) for topic, entries in sorted(groups.items())}
    lines += [("Larger nodes represent more source files. Select a card below to open the topic catalog. "
                  "Card percentages count unique IDs."), "",
                  graphic("constellation", constellation(file_counts),
                          ", ".join(f"{t}: {n} files" for t,n in file_counts.items()), width="100%"), ""]
    tiles = []
    for i, (topic, n) in enumerate(topics.items()):
        color = (CYAN, VIOLET, MINT)[i % 3]
        tiles.append(graphic("topic-"+topic.lower(), card(topic, n, total, color),
                             f"{topic.replace('-', ' ')}: {n} of {total}", "#topic-"+topic.lower()))
    lines.extend([gallery(tiles), ""])
    if len(history) > 1:
        lines.extend(["## Timeline", "",
                      ("The line counts current problem IDs by their earliest author date in local C++ history. "
                      "Renames and additional versions count once."), "",
                      graphic("timeline", timeline(history),
                              f"{history[0][1]} IDs on {history[0][0]} to {history[-1][1]} on {history[-1][0]}",
                              width="100%"), ""])
    if picks:
        lines.extend(["## Featured problems", "", "| Problem | Rating | Technique | Source |",
                      "| --- | ---: | --- | --- |"])
        for key in picks:
            lines.append(f"| [{key} · {title(key)}]({url(key)}) | {ratings[key] or '—'} | "
                         f"{featured[key]} | {sources(key)} |")
        lines.append("")
    lines.extend(["## Problem catalog", "",
                  (f"Expand a topic to browse its solutions. IDs open Codeforces. Ratings and tags come from "
                  f"the [Codeforces API]({API}). A dash indicates unavailable data."), ""])
    for topic, count in topics.items():
        lines.extend([f'<a name="topic-{topic.lower()}"></a>', "",
                      (f"<details><summary><strong>{topic.replace('-', ' ')}</strong> · "
                      f"{count} problem{'s' if count != 1 else ''}</summary>"), "",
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
                  ("Save a file such as `455A.cpp` or `123A1.cpp` in the repository root. "
                  "Use Python 3.9+ with the standard library."), "",
                  "```powershell", "py organize.py --dry-run", "py organize.py", "```", "",
                  ("Review the suggested topic in [problems.json](problems.json). "
                  "Edit it and rerun [organize.py](organize.py) to move a problem. "
                  "Extra versions receive numbered suffixes. Unknown IDs stay in place. "
                  "Use `--refresh` to update cached metadata. The organizer regenerates "
                  "this README and its [SVG graphics](assets/readme/) with "
                  "[dashboard.py](dashboard.py) and [algorithms.py](algorithms.py). "
                  "The timeline appears when local Git history spans multiple dates.")])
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
    update(CACHE, json.dumps(catalog, sort_keys=True, indent=2) + "\n")
    update(ROOT / "README.md", readme(groups, catalog))


if __name__ == "__main__":
    main()

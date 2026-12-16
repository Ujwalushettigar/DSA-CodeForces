"""Organize Codeforces C++ files and rebuild the Markdown catalog."""
import argparse
from collections import defaultdict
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


def readme(groups, catalog):
    count = sum(map(len, groups.values()))
    lines = ["# DSA-CodeForces", "",
             "C++ practice by [UjwalShettigar](https://codeforces.com/profile/UjwalShettigar) "
             "on Codeforces. Each source is a standalone program.", "",
             f"**{count} unique problems** across **{len(groups)} topics**. "
             "Counts describe stored code. Judge verdicts are unverified.", "",
             "## Topic summary", "", "| Topic | Problems |", "| --- | ---: |"]
    for topic in sorted(groups):
        lines.append(f"| [{topic.replace('-', ' ')}](#{topic.lower()}) | {len(groups[topic])} |")
    lines.extend(["", "## Problem index", "",
                  "Use **Ctrl+F** to find an ID, title or tag. IDs open Codeforces. "
                  "Topics describe the implementation. Tags and ratings come from the "
                  f"[Codeforces API]({API}). A dash means unavailable."])
    for topic, entries in sorted(groups.items()):
        lines.extend(["", "### " + topic.replace("-", " "), "",
                      "| ID | Problem | Rating | Codeforces tags | Source |",
                      "| --- | --- | ---: | --- | --- |"])
        for key in sorted(entries, key=lambda k: (int(ID.match(k)[1]), k)):
            contest, index = ID.match(key).groups()
            url = f"https://codeforces.com/problemset/problem/{contest}/{index}"
            info = catalog[key]
            name = info["name"].replace("|", r"\|")
            tags = ", ".join(info["tags"]) or "—"
            links = " · ".join(f"[C++{i or ''}]({path.as_posix()})"
                               for i, path in enumerate(entries[key]))
            lines.append(f"| [{key}]({url}) | {name} | {info['rating'] or '—'} | {tags} | {links} |")
    lines.extend(["", "## Adding solutions", "",
                  "Save a file such as `455A.cpp` or `123A1.cpp` in the repository root. "
                  "Use Python 3.9+ with the standard library.", "",
                  "```powershell", "py organize.py --dry-run", "py organize.py", "```", "",
                  "Review automatic topic suggestions in [problems.json](problems.json). "
                  "Edit the topic and rerun [organize.py](organize.py) to move a problem. "
                  "Extra versions receive numbered suffixes. Unknown IDs stay in place. "
                  "Use `--refresh` to update cached metadata. The script regenerates this README."])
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

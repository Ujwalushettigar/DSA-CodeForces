"""Animated SVG demonstrations. Each diagram is computed from a small example."""

from collections import deque

from dashboard import (
    CYAN,
    MINT,
    MUTED,
    TRACK,
    VIOLET,
    WHITE,
    box,
    dot,
    group,
    label,
    line,
    panel,
    styles,
)


class Scene:
    def __init__(self):
        self.parts = []
        self.rules = []

    def track(self, shape, frames, prop="opacity"):
        """Interpolate normalized keyframes, holding the last state before replay."""
        name = f"a{len(self.rules)}"
        keys = "".join(f"{t:.2f}%{{{prop}:{v}}}" for t, v in frames)
        self.rules.append(
            f"@keyframes {name}{{{keys}}}.{name}{{animation:{name} 10s ease-in-out infinite}}"
        )
        self.parts.append(group(shape, f'class="{name}"'))

    def reveal(self, shape, at, duration=3):
        self.track(shape, [(0, 0), (at, 0), (at + duration, 1), (92, 1), (100, 0)])

    def render(self, title, caption, index):
        return panel(
            426,
            225,
            title + " — " + caption,
            styles("".join(self.rules))
            + label(20, 32, title, 21, WHITE, 650)
            + label(402, 31, f"0{index} / 08", 14, CYAN, 600, "end", True)
            + "".join(self.parts)
            + label(20, 205, caption, 15, MUTED),
        )


def traverse(scene, mode):
    tree = mode == "tree"
    breadth = mode == "bfs"
    points = [(213, 61), (114, 107), (312, 107), (60, 155), (163, 155), (263, 155), (365, 155)]
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]
    if not tree:
        edges += [(3, 4), (4, 5), (5, 6)]
    adj = [[] for _ in points]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
        scene.parts.append(line(f"M{points[a][0]} {points[a][1]}L{points[b][0]} {points[b][1]}", "#405880"))
    seen = {0}
    visits = []
    walk = [0]

    def dfs(v):
        visits.append((v, len(walk) - 1))
        for child in adj[v]:
            if child not in seen:
                seen.add(child)
                walk.append(child)
                dfs(child)
                walk.append(v)

    if breadth:
        queue = deque([(0, 0)])
        while queue:
            v, depth = queue.popleft()
            visits.append((v, depth))
            for child in adj[v]:
                if child not in seen:
                    seen.add(child)
                    queue.append((child, depth + 1))
        for level in range(3):
            for v, depth in visits:
                if depth != level:
                    continue
                x, y = points[v]
                at = 5 + level * 26
                wave = group(
                    dot(0, 0, 19, "none", f'stroke="{MINT}" stroke-width="1.5"'),
                    'class="transient" display="none"',
                )
                scene.track(
                    wave,
                    [
                        (0, f"translate({x}px,{y}px) scale(0)"),
                        (at, f"translate({x}px,{y}px) scale(0)"),
                        (at + 19, f"translate({x}px,{y}px) scale(2.2)"),
                    ],
                    "transform",
                )
                ring = scene.parts.pop()
                scene.track(ring, [(0, 0), (at, 0), (at + 4, 0.9), (at + 19, 0), (100, 0)])
    else:
        dfs(0)
        frames = [(5 + 6 * i, f"translate({points[v][0]}px,{points[v][1]}px)") for i, v in enumerate(walk)]
        frames += [(95, frames[-1][1]), (100, frames[0][1])]
        scene.track(
            group(
                dot(0, 0, 21, "none", f'stroke="{CYAN}" stroke-width="3"'),
                'class="transient" display="none"',
            ),
            [(0, frames[0][1])] + frames,
            "transform",
        )
    for v, step in visits:
        x, y = points[v]
        scene.parts.append(
            dot(x, y, 15, TRACK) + label(x, y + 5, chr(65 + v), 15, WHITE, 600, "middle")
        )
        active = dot(x, y, 15, MINT if breadth else CYAN) + label(
            x, y + 5, chr(65 + v), 15, "#09172b", 700, "middle"
        )
        scene.reveal(active, 5 + step * (26 if breadth else 6))


def sorting(scene):
    values = [5, 2, 7, 1, 4, 6, 3]
    states = [values.copy()]
    for end in reversed(range(1, len(values))):
        for i in range(end):
            if values[i] > values[i + 1]:
                values[i], values[i + 1] = values[i + 1], values[i]
                states.append(values.copy())
    for v in values:
        frames = []
        for i, state in enumerate(states):
            x = (state.index(v) - values.index(v)) * 50
            frames.append((5 + i * 78 / (len(states) - 1), f"translateX({x}px)"))
        x = 47 + values.index(v) * 50
        shape = box(x, 170 - v * 16, 32, v * 16, CYAN if v % 2 else VIOLET, 5)
        scene.track(shape, [(0, frames[0][1])] + frames + [(95, "translateX(0px)")], "transform")
        item = scene.parts.pop()
        scene.track(item, [(0, 0), (5, 1), (92, 1), (100, 0)])


def cells(scene, values):
    for i, v in enumerate(values):
        x = 33 + 46 * i
        scene.parts.append(
            box(x, 87, 39, 42, TRACK, 7) + label(x + 19, 114, v, 17, WHITE, 600, "middle", True)
        )


def search(scene):
    values = [2, 5, 7, 11, 14, 18, 23, 29]
    cells(scene, values)
    lo, hi = 0, len(values) - 1
    step = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        at = 4 + step * 27
        match = values[mid] == 23
        color = MINT if match else CYAN
        shape = (
            line(f"M{33 + 46 * lo} 140h{46 * (hi - lo) + 39}", color, 3)
            + box(33 + 46 * mid, 87, 39, 42, color, 6)
            + label(52 + 46 * mid, 114, values[mid], 17, "#09172b", 700, "middle")
            + label(52 + 46 * mid, 76, "mid", 14, color, 600, "middle", True)
        )
        if match:
            scene.reveal(shape, at)
            break
        scene.track(
            group(shape, 'class="transient" display="none"'),
            [(0, 0), (at, 0), (at + 3, 1), (at + 23, 1), (at + 27, 0), (100, 0)],
        )
        lo, hi = (mid + 1, hi) if values[mid] < 23 else (lo, mid - 1)
        step += 1


def matrix(scene):
    dp = [[1] * 6 for _ in range(4)]
    for r, row in enumerate(dp):
        for c in range(len(row)):
            if r and c:
                row[c] = dp[r - 1][c] + row[c - 1]
            x, y = 47 + 56 * c, 49 + 33 * r
            scene.parts.append(box(x, y, 51, 28, TRACK))
            shape = box(x, y, 51, 28, VIOLET if r and c else CYAN) + label(
                x + 25, y + 20, row[c], 16, "#0b1430", 700, "middle"
            )
            scene.reveal(shape, 4 + (r * 6 + c) * 3.5)


def window(scene):
    values = [4, 1, 3, 2, 7, 5, 1, 6]
    cells(scene, values)
    frames = []
    for i in range(6):
        at = 4 + i * 14
        shift = f"translateX({46 * i}px)"
        frames.extend([(at, shift), (at + 9, shift)])
        total = label(213, 171, f"sum = {sum(values[i : i + 3])}", 18, MINT, 600, "middle", True)
        scene.track(
            group(total, 'class="transient" display="none"') if i else total,
            [(0, 0), (at, 0), (at + 1, 1), (at + 9, 1), (at + 10, 0), (100, 0)],
        )
    rect = '<rect x="29" y="82" width="139" height="52" rx="9" fill="none" stroke="#48e8b1" stroke-width="3"/>'
    scene.track(
        rect, [(0, frames[0][1])] + frames + [(94, frames[-1][1]), (100, frames[0][1])], "transform"
    )


def buffers(scene):
    for row, name in enumerate(["LIFO", "FIFO"]):
        y = 64 + 65 * row
        scene.parts.append(label(21, y + 24, name, 16, MUTED, 600, mono=True))
        scene.parts.append(line(f"M89 {y - 5}H304 M89 {y + 41}H304", "#51668c"))
        for i in range(4):
            # Insert from the right. Pop from the right or dequeue from the left.
            x = 94 + i * 52
            start = 4 + i * 10
            end = 50 + (i if row else 3 - i) * 10
            dest = 340 if not row else 71
            item = box(x, y, 43, 36, CYAN if row else VIOLET, 6) + label(
                x + 21, y + 24, i + 1, 17, "#09172b", 700, "middle"
            )
            frames = [
                (0, 340 - x),
                (start, 340 - x),
                (start + 7, 0),
                (end, 0),
                (end + 8, dest - x),
                (100, dest - x),
            ]
            scene.track(item, [(t, f"translateX({v}px)") for t, v in frames], "transform")
            item = scene.parts.pop()
            scene.track(
                item, [(0, 0), (start, 0), (start + 5, 1), (end, 1), (end + 8, 0), (100, 0)]
            )


def examples(topics):
    specs = [
        ("dfs", "Graphs", "Depth-first search", "Explore one branch, then backtrack."),
        (
            "bfs",
            "Graphs",
            "Breadth-first search",
            "Visit every vertex at the same distance together.",
        ),
        ("sort", "Sorting", "Bubble sort", "Swap adjacent values that are out of order."),
        ("search", "Binary-Search", "Binary search", "Find 23 by discarding half of the interval."),
        (
            "dp",
            "Dynamic-Programming",
            "Dynamic programming",
            "Count paths from the top left using up + left.",
        ),
        ("window", "Sliding-Window", "Sliding window", "Sum three adjacent values at a time."),
        (
            "buffers",
            "Stack-and-Queue",
            "Stack and queue",
            "Insert 1 to 4. Compare the removal order.",
        ),
        ("tree", "Trees", "Tree traversal", "Preorder visits the root, then left and right."),
    ]
    for i, (slug, folder, name, caption) in enumerate(specs, 1):
        if folder not in topics:
            continue
        scene = Scene()
        scene.parts.append(styles(".transient{display:inline}"))
        if slug in ("dfs", "bfs", "tree"):
            traverse(scene, slug)
        else:
            {"sort": sorting, "search": search, "dp": matrix, "window": window, "buffers": buffers}[
                slug
            ](scene)
        yield slug, folder, name + " — " + caption, scene.render(name, caption, i)

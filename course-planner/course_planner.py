"""Course Planner: topological sort (DFS) and cycle detection.

Input file: one chain per line, e.g.  Math101 -> Math201 -> Algo
"""
import argparse

WHITE, GRAY, BLACK = 0, 1, 2


class CycleError(Exception):
    def __init__(self, cycle):
        self.cycle = cycle
        super().__init__("cycle: " + " -> ".join(cycle))


def read_courses(text):
    """Return adjacency lists: course -> courses that need it."""
    graph = {}
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if not line:
            continue
        names = [n.strip() for n in line.split("->")]
        if not all(names):
            raise ValueError(f"bad line: {line}")
        for name in names:
            graph.setdefault(name, [])
        for before, after in zip(names, names[1:]):
            if after not in graph[before]:
                graph[before].append(after)
    return graph


def topological_order(graph):
    """Decreasing DFS finish time. Raises CycleError on a back edge."""
    color = {u: WHITE for u in graph}
    finished = []
    for root in graph:
        if color[root] != WHITE:
            continue
        color[root] = GRAY
        stack = [(root, iter(graph[root]))]
        while stack:
            u, rest = stack[-1]
            v = next(rest, None)
            if v is None:
                stack.pop()
                color[u] = BLACK
                finished.append(u)
            elif color[v] == GRAY:
                path = [node for node, _ in stack]
                raise CycleError(path[path.index(v):] + [v])
            elif color[v] == WHITE:
                color[v] = GRAY
                stack.append((v, iter(graph[v])))
    return finished[::-1]


def semesters(graph, limit=3):
    """Greedy plan: courses heading the longest chains go first."""
    if limit < 1:
        raise ValueError("limit must be at least 1")
    order = topological_order(graph)
    height = {}
    for u in reversed(order):
        height[u] = 1 + max((height[v] for v in graph[u]), default=0)
    waiting = {u: 0 for u in graph}
    for u in graph:
        for v in graph[u]:
            waiting[v] += 1
    ready = [u for u in order if waiting[u] == 0]
    plan = []
    while ready:
        ready.sort(key=lambda u: -height[u])
        term, ready = ready[:limit], ready[limit:]
        plan.append(term)
        for u in term:
            for v in graph[u]:
                waiting[v] -= 1
                if waiting[v] == 0:
                    ready.append(v)
    return plan


def main():
    ap = argparse.ArgumentParser(description="Plan courses by prerequisites.")
    ap.add_argument("file", nargs="?", default="courses.txt")
    ap.add_argument("--limit", type=int, default=3, help="courses per semester")
    args = ap.parse_args()
    if args.limit < 1:
        ap.error("--limit must be at least 1")
    with open(args.file, encoding="utf-8") as f:
        graph = read_courses(f.read())
    try:
        print("Study order:", ", ".join(topological_order(graph)))
        for i, term in enumerate(semesters(graph, args.limit), 1):
            print(f"Semester {i}: {', '.join(term)}")
    except CycleError as e:
        raise SystemExit(f"Impossible plan, {e}")


if __name__ == "__main__":
    main()

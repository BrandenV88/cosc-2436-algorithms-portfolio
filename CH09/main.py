"""
Lab: "Cheapest Route" -- Weighted Graphs and Dijkstra's Algorithm

Part 1: Implement Dijkstra's algorithm (dict-of-dicts weighted graph).
Part 2: Compare BFS "fewest hops" vs Dijkstra "lowest cost" on a small
        San Francisco style map (Twin Peaks -> Golden Gate Bridge).
Part 3: Break Dijkstra's algorithm on purpose with a negative-weight edge.
"""

from collections import deque

INFINITY = float("inf")


# ---------------------------------------------------------------------------
# PART 1: Weighted graphs and Dijkstra's algorithm
# ---------------------------------------------------------------------------

def find_lowest_cost_node(costs, processed):
    """
    Greedy selection step: among all nodes NOT already in `processed`,
    return the node with the smallest current cost. Return None if there
    are no more unprocessed nodes with a finite cost.
    """
    lowest_cost = INFINITY
    lowest_cost_node = None

    for node, cost in costs.items():
        if node not in processed and cost < lowest_cost:
            lowest_cost = cost
            lowest_cost_node = node

    return lowest_cost_node


def dijkstra(graph, start, finish):
    """
    Run Dijkstra's algorithm on a weighted graph represented as a
    dict-of-dicts, e.g. graph["start"] = {"a": 6, "b": 2}.

    Returns a tuple (costs, parents).
    """
    costs = {}
    parents = {}

    for node in graph:
        costs[node] = INFINITY
        parents[node] = None

    for neighbor, weight in graph[start].items():
        costs[neighbor] = weight
        parents[neighbor] = start

    processed = []
    node = find_lowest_cost_node(costs, processed)

    while node is not None:
        cost = costs[node]
        neighbors = graph[node]
        for neighbor, weight in neighbors.items():
            new_cost = cost + weight
            if new_cost < costs[neighbor]:
                costs[neighbor] = new_cost
                parents[neighbor] = node
        # `processed` is required because Dijkstra's algorithm is greedy:
        # once a node is processed we are declaring "this is the final,
        # cheapest way to reach it." Without this list, the same
        # already-finalized node would keep being picked as the cheapest
        # (its cost never grows on its own), so the loop would never
        # terminate and we'd redo the same relaxations over and over
        # instead of making progress toward unprocessed nodes.
        processed.append(node)
        node = find_lowest_cost_node(costs, processed)

    return costs, parents


def build_path(parents, start, finish):
    """
    Walk the parents table backwards from `finish` to `start`, then
    reverse the result so it reads start -> ... -> finish.
    """
    path = []
    node = finish
    while node is not None:
        path.append(node)
        node = parents.get(node)
    path.reverse()
    return path


# Book's warm-up graph: Start / A / B / Finish (dict-of-dicts)
book_graph = {}
book_graph["start"] = {"a": 6, "b": 2}
book_graph["a"] = {"finish": 1}
book_graph["b"] = {"a": 3, "finish": 5}
book_graph["finish"] = {}


# ---------------------------------------------------------------------------
# PART 2: Fewest hops vs. lowest cost (Twin Peaks -> Golden Gate Bridge)
# ---------------------------------------------------------------------------

def bfs_shortest_path(graph, start, finish):
    """
    Provided from Chapter 6: breadth-first search finds the path with the
    FEWEST EDGES (hops) on an unweighted graph (dict-of-lists). This
    function is already implemented for you -- study it, don't edit it.
    """
    queue = deque([start])
    visited = set([start])
    parents = {start: None}

    while queue:
        node = queue.popleft()
        if node == finish:
            break
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                parents[neighbor] = node
                queue.append(neighbor)

    path = []
    node = finish
    while node is not None:
        path.append(node)
        node = parents.get(node)
    path.reverse()
    return path


# Unweighted version (dict-of-lists) -- same map, ignoring travel time.
sf_unweighted = {
    "twin_peaks": ["a", "c"],
    "a": ["b"],
    "b": ["golden_gate"],
    "c": ["d"],
    "d": ["e"],
    "e": ["golden_gate"],
    "golden_gate": [],
}

# Weighted version (dict-of-dicts) -- edge weights are travel time.
# The 3-segment route (twin_peaks -> a -> b -> golden_gate) is SLOWER
# than the 4-segment route (twin_peaks -> c -> d -> e -> golden_gate).
sf_weighted = {
    "twin_peaks": {"a": 10, "c": 3},
    "a": {"b": 10},
    "b": {"golden_gate": 10},
    "c": {"d": 3},
    "d": {"e": 3},
    "e": {"golden_gate": 3},
    "golden_gate": {},
}


def path_cost(graph, path):
    """Sum the edge weights along a path in a weighted graph."""
    return sum(graph[a][b] for a, b in zip(path, path[1:]))


# ---------------------------------------------------------------------------
# PART 3: Break Dijkstra's algorithm on purpose (negative-weight edge)
# ---------------------------------------------------------------------------

# Trade graph with a negative-weight edge (a -> b costs -10).
# The TRUE cheapest route start -> a -> b -> finish costs 2 + (-10) + 5 = -3,
# but Dijkstra's algorithm will mark "b" as processed too early (via the
# direct start -> b edge, cost 1) and never reconsider it once the cheaper
# path through "a" is discovered.
negative_graph = {
    "start": {"b": 1, "a": 2},
    "a": {"b": -10, "finish": 100},
    "b": {"finish": 5},
    "finish": {},
}
trade_graph = negative_graph  # alias, in case the spec's name is expected


def main():
    print("=== Part 1: Book's Start/A/B/Finish graph ===")
    costs, parents = dijkstra(book_graph, "start", "finish")
    print("Costs:", costs)
    print("Parents:", parents)
    path = build_path(parents, "start", "finish")
    print("Path:", " -> ".join(path))
    print()

    print("=== Part 2: Twin Peaks -> Golden Gate Bridge ===")
    bfs_path = bfs_shortest_path(sf_unweighted, "twin_peaks", "golden_gate")
    print("BFS fewest-hops path:", " -> ".join(bfs_path))
    print("BFS hop count:", len(bfs_path) - 1)
    print("BFS path's actual travel time:", path_cost(sf_weighted, bfs_path))

    sf_costs, sf_parents = dijkstra(sf_weighted, "twin_peaks", "golden_gate")
    dijkstra_path = build_path(sf_parents, "twin_peaks", "golden_gate")
    print("Dijkstra lowest-cost path:", " -> ".join(dijkstra_path))
    print("Dijkstra hop count:", len(dijkstra_path) - 1)
    print("Dijkstra total cost:", sf_costs["golden_gate"])

    # BFS thinks "shortest" means FEWEST EDGES: every segment counts as 1,
    # so it picks the 3-segment route and ignores how long each takes.
    # Dijkstra thinks "shortest" means LOWEST TOTAL WEIGHT: it happily takes
    # the 4-segment route because the segments are quick (12 vs 30). The two
    # answers disagree because they are answering different questions.
    print()

    print("=== Part 3: Negative-weight edge breaks Dijkstra ===")
    neg_costs, neg_parents = dijkstra(negative_graph, "start", "finish")
    print("Costs:", neg_costs)
    print("Parents:", neg_parents)
    neg_path = build_path(neg_parents, "start", "finish")
    print("Path:", " -> ".join(neg_path))
    print("Dijkstra's reported cost to finish:", neg_costs["finish"])
    print("True cheapest cost (by hand): 2 + (-10) + 5 = -3")

    # Hand-trace: "b" has the cheapest direct cost (1), so it is picked
    # first and marked processed -- and finish is set to 1 + 5 = 6. Only
    # afterward is "a" processed, revealing a -> b at -10, so costs["b"]
    # drops to -8. But "b" is already processed, so its neighbor "finish"
    # is never re-relaxed with that better value and stays stale at 6
    # instead of -3. The broken assumption: once Dijkstra finalizes a node
    # it never reconsiders it, and that is only safe if costs can't shrink
    # later -- a negative edge breaks that. Bellman-Ford handles this case.

    # Reflection: in real routing software the edge "cost" can be travel
    # time, distance, tolls, elevation gain, fuel use, or network latency.
    # Swapping what you measure changes which route wins (fastest vs.
    # cheapest vs. flattest) without changing a single line of the
    # algorithm -- the algorithm only minimizes whatever number you put
    # on the edges (as long as none of them are negative).


if __name__ == "__main__":
    main()

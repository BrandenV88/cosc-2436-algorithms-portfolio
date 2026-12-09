# CH09 Lab Report: Dijkstra's Algorithm

## Test Results

```text
=== Part 1: Book's Start/A/B/Finish graph ===
Costs: {'start': inf, 'a': 5, 'b': 2, 'finish': 6}
Parents: {'start': None, 'a': 'b', 'b': 'start', 'finish': 'a'}
Path: start -> b -> a -> finish

=== Part 2: Twin Peaks -> Golden Gate Bridge ===
BFS fewest-hops path: twin_peaks -> a -> b -> golden_gate
BFS hop count: 3
BFS path's actual travel time: 30
Dijkstra lowest-cost path: twin_peaks -> c -> d -> e -> golden_gate
Dijkstra hop count: 4
Dijkstra total cost: 12

=== Part 3: Negative-weight edge breaks Dijkstra ===
Costs: {'start': inf, 'a': 2, 'b': -8, 'finish': 6}
Parents: {'start': None, 'a': 'start', 'b': 'a', 'finish': 'b'}
Path: start -> a -> b -> finish
Dijkstra's reported cost to finish: 6
True cheapest cost (by hand): 2 + (-10) + 5 = -3
```

## Reflection Questions

1. **Explain Dijkstra's algorithm to someone who has never programmed.**

Picture a map where you start at one town, always walk to the closest unvisited town you can reach next, and update the fastest total time to nearby towns along the way until you get where you're going. You keep doing that until you reach your destination with the lowest total time on the board

2. **Why does the algorithm always pick the cheapest unprocessed node next, instead of going in order?**

Going with the cheapest spot next means you already have the fastest way there, so you don't waste time taking a slow path first that could end up costing more later. Since all step costs are positive, any other path you find later can only add more cost rather than beat what you already locked in.

3. **Where does the "cost" on an edge come from in real routing software, and how does changing what you measure change the answer without changing the algorithm?**

  In map apps, edge costs can be distance, drive time, tolls, or traffic, so switching from distance to heavy traffic can pick a different route using the exact same rules. You just plug a different number into the edge weights, and the algorithm finds the best route for whatever you care about most.

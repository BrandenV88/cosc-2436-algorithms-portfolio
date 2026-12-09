# CH10 Lab Report: Greedy Algorithms

## Test Results

```text
Part 1: Scheduled classes
[('Art', 9.0, 10.0), ('Math', 10.0, 11.0), ('Music', 11.0, 12.0)]
Part 2: Greedy knapsack choice
[('stereo', 3000, 4)]
Part 2: Greedy knapsack value
3000
Part 2: Brute-force knapsack choice
[('laptop', 2000, 3), ('guitar', 1500, 1)]
Part 2: Brute-force knapsack value
3500
Part 2: Gap between brute force and greedy
500
Part 3: Stations chosen, in order
['kone', 'ktwo', 'kthree', 'kfive']
Part 3: Exact solver combinations to check for 5 stations
32
Part 3: Exact solver combinations to check for 20 stations
1048576
Part 3: Exact solver combinations to check for 100 stations
1267650600228229401496703205376
Reflection
Huffman tree construction is a greedy algorithm that repeatedly merges the two lowest-frequency nodes. Unlike knapsack or set cover, it is exactly optimal: it produces a prefix code with the minimum possible total encoded length, so it is not an approximation.
```

## Reflection Questions

1. **Explain the greedy strategy to someone who has never programmed.**

   Greedy means grabbing whatever looks best right now and never changing your mind.

2. **Greedy was perfect for scheduling and wrong for the knapsack. What changed about the problem?**

   The knapsack has a size limit, so taking the stereo blocked the better laptop plus guitar combo.

3. **You already wrote a greedy algorithm in an earlier lab: building the Huffman tree in Chapter 7 repeatedly merges the two lowest-frequency nodes. Is that one exactly optimal, or an approximation?**

   Huffman is exactly optimal, not an approximation.

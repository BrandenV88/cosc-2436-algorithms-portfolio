# CH04 Lab Report: Quicksort

## Test Results

```text
Part 1: Divide & Conquer warm-ups
recursive_sum: 52
recursive_count: 12
recursive_max: 10
binary_search_recursive (target=8): 9
binary_search_recursive (target=99): -1

Part 2: Quicksort
first pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
random pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
middle pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

Part 3: Benchmark
shape             strategy    result
------------------------------------------------
unsorted          first       0.000796 s
unsorted          random      0.000939 s
sorted            first       RecursionError
sorted            random      0.000831 s
reverse sorted    first       RecursionError
reverse sorted    random      0.000835 s
```

## Reflection Questions

1. **Explain quicksort to someone who has never programmed.**

   First, you pick one random paper from the middle, let's say someone whose name is Jeff. That chosen paper will be your pivot for the task. You put everyone before Jeff on the left and everyone after him on the right, then do the same thing with each smaller group until everyone is in order.

2. **A random pivot usually avoids the worst case. Why does randomness help here?**

   When you pick a random pivot, it ensures that no specific input data can trick the algorithm into bad splits.A random pick makes it much less likely that the list is split into lopsided piles over and over, which is what caused the RecursionError when using the first item on sorted lists.

3. **Where does sorting show up in software you actually use?**

   Any file system, since folders can be sorted by name, size, and date. Music and video apps use it too, like sorting playlists by song title, artist, or how recently you played them

# CH08 Lab Report: Balanced Trees

## Test Results

```text
=== PART 1: Basic BST operations ===
[20, 30, 40, 50, 70]
3
True
3
=== PART 2: Same values, different insertion order ===
Tree A height: 4
Tree B height: 12
Tree A in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree B in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree A search comparisons for largest value: 3
Tree B search comparisons for largest value: 12
=== PART 3: AVL rotations fix the shape ===
AVL tree height after sorted insertion: 4
=== REFLECTION ===
See comments above for the reflection table.
```

## Reflection Questions

1. **Explain a binary search tree to someone who has never programmed.**

   A binary search tree is a higher or lower guessing game drawn as a map. Each box holds a number, and you go left for smaller or right for bigger until you find what you want.

2. **A tree built from sorted input performs no better than a plain list. Explain why, using your own two trees.**

   Adding numbers in sorted order makes each new one go right, so the tree never splits and turns into one long line like a list. In my lab, the sorted tree took 12 steps to find 80, while the messy-order tree took only 3.

3. **Chapter 8 says balanced trees are used for database indexes. Based on what you built, why is a tree a good fit for that job?**

   Databases need to look things up fast and add new things fast. A sorted array is quick to search but slow to add to, because everything has to shift.

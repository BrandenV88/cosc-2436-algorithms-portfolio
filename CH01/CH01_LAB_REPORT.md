# CH01 Lab Report: Binary Search

## Test Results

```text
9
10
9
2
128
7
8
256
8
9
1024
10
11
2048
11
12
10
10
3
100
100
6
1000
1000
9
10000
10000
13
100000
100000
16
1000000
1000000
19
10
11
```

The output prints in groups. First come the index and step count for linear search on the sample list, then the same for binary search. Next, for each book size (128, 256, 1024, 2048), the size, the worst-case binary search steps, and the formula estimate. After that come the growth test results, which show the list size, the linear search steps, and the binary search steps. The last two lines are the bonus: the worst-case binary search steps for 1024 and 2048 items.

The growth chart (`search_comparison.png`) compares the two searches as the list gets bigger. Linear search climbs in step with the list: a list of 1,000,000 items takes 1,000,000 steps. Binary search stays almost flat near the bottom of the chart, going from 3 steps at 10 items to only 19 steps at 1,000,000 items.

## Reflection Questions

1. **Explain binary search to someone who has never programmed.**

   Binary search means opening to the middle, eliminating half, and repeating. Tossing out half the choices every time helps you find what you want way faster, even when you have a ton of options to look through.

2. **Doubling the list adds only one step to binary search. Why does that happen?**

   Each loop iteration cuts the remaining items in half, and doubling the list means only one extra cut at the start. In the test results, going from 10 items to 1,000,000 items only went from 3 steps up to 19.

3. **Where does binary search show up in real software?**

   Search engines, such as looking up usernames on Facebook or searching on Google. Phone contacts and search bars that guess what you're typing can cut the list in half to find the target quicker.

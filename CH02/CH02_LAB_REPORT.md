# CH02 Lab Report: Selection Sort

## Test Results

```text
3
0
0
[2, 3, 5, 6, 10]
[]
[1, 4, 4]
[9, 1, 5]
['Radiohead', 'Kishore Kumar', 'Wilco', 'Neutral Milk Hotel', 'Beck', 'The Strokes', 'The Black Keys']

Hip-hop ranking:
['Drake', 'Kendrick Lamar', 'Kanye West', 'Travis Scott', 'J. Cole']
```

## Reflection Questions

1. **Explain selection sort to someone who has never programmed.**

   I would say it is like sorting a file cabinet or a bookshelf. Start by finding the smallest item first and move it to the front, then move on to the next smallest. You then keep repeating that same step for the leftover items until everything is lined up from smallest to biggest.

2. **Your list gets twice as long. Does selection sort do twice the work, or more?**

   It does more than twice the work, about four times as much. When the list doubles in length, selection sort makes twice as many passes, and each pass also has about twice as many items to check. Twice as many passes times twice as much work per pass gives four times the work, which matches the O(n²) running time. That extra work is why a longer list slows selection sort down much faster than people might expect.

3. **Chapter 2 says arrays are used more often than linked lists in practice. Based on what you built, why would that be?**

   In selection sort we search through the list a lot. With an array, we can jump right to any spot. With a linked list, we have to follow the chain slowly. Jumping straight to spots makes reading items much quicker and a bit easier in everyday code.

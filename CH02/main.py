"""
Lab Exercise: Selection Sort
Course: Introduction to Algorithms
Reference: Grokking Algorithms, Chapter 2 -- Selection Sort

Complete the TODOs below to implement:
  1. find_smallest(arr)
  2. selection_sort(arr)
  3. rank_artists(plays)
"""


def find_smallest(arr):
    """
    Return the INDEX of the smallest element in arr.

    Steps (from the text):
      - Assume the first element is the smallest to start.
      - Track both the smallest value seen so far and its index.
      - Loop over the remaining elements, updating both variables
        whenever a smaller value is found.
      - Return the index (not the value).
    """
    # Assume the first element is the smallest to start
    smallest_value = arr[0]
    smallest_index = 0

    # Loop over the rest of the list (from index 1 to end)
    # if arr[i] is smaller than smallest_value, update
    # smallest_value and smallest_index
    for i in range(1, len(arr)):
        if arr[i] < smallest_value:
            smallest_value = arr[i]
            smallest_index = i

    # Return smallest_index
    return smallest_index


def selection_sort(arr):
    """
    Return a NEW list containing the elements of arr sorted from
    smallest to largest. The original list must NOT be modified.

    Steps (from the text):
      1. Make a copy of the input list so the original is not mutated.
      2. Create an empty result list.
      3. Loop once for each element: call find_smallest on the copy,
         pop that element out of the copy, and append it to the result.
      4. Return the result list.
    """
    # Make a copy of arr (do not sort arr itself)
    arr_copy = arr[:]

    # Create an empty list to hold the sorted result
    result = []

    # Loop while the copy still has elements:
    #       - find the index of the smallest value in the copy
    #       - pop that value out of the copy
    #       - append it to the result list
    while arr_copy:
        smallest_index = find_smallest(arr_copy)
        smallest_value = arr_copy.pop(smallest_index)
        result.append(smallest_value)

    # Return the result list
    return result


def rank_artists(plays):
    """
    plays: a dict mapping artist name -> play count

    Return a list of artist names ordered from MOST played to
    LEAST played. Reuse your selection sort logic (either find the
    largest remaining play count each pass, or sort ascending and
    reverse the result).
    """
    # Build a list of (artist, play_count) pairs
    artist_counts = list(plays.items())
    remaining = artist_counts[:]

    # Use selection-sort-style logic to order the artists by
    # play count, from most played to least played
    result = []

    while remaining:
        largest_index = 0
        largest_count = remaining[0][1]

        # Loop to find the index of the largest play count
        for i in range(1, len(remaining)):
            if remaining[i][1] > largest_count:
                largest_count = remaining[i][1]
                largest_index = i

        # Pop the artist pair with the largest count and append artist name
        largest_pair = remaining.pop(largest_index)
        result.append(largest_pair[0])

    # Return the list of artist names in that order
    return result


if __name__ == "__main__":
    # ---- Part 1 tests: find_smallest ----
    print(find_smallest([5, 3, 6, 2, 10]))   # expected: 3
    print(find_smallest([1, 2, 3]))          # expected: 0
    print(find_smallest([7]))                # expected: 0

    # ---- Part 2 tests: selection_sort ----
    print(selection_sort([5, 3, 6, 2, 10]))  # expected: [2, 3, 5, 6, 10]
    print(selection_sort([]))                # expected: []
    print(selection_sort([4, 4, 1]))         # expected: [1, 4, 4]

    original = [9, 1, 5]
    selection_sort(original)
    print(original)                          # expected: [9, 1, 5] (unchanged!)

    # ---- Part 3 test: rank_artists ----
    plays = {
        "Radiohead": 156,
        "Kishore Kumar": 141,
        "The Black Keys": 35,
        "Neutral Milk Hotel": 94,
        "Beck": 88,
        "The Strokes": 61,
        "Wilco": 111,
    }
    print(rank_artists(plays))
    # expected: ['Radiohead', 'Kishore Kumar', 'Wilco', 'Neutral Milk Hotel',
    #            'Beck', 'The Strokes', 'The Black Keys']

    # ---- Bonus: Hip-hop/Rap artists test ----
    hip_hop_plays = {
        "Drake": 450,
        "Kanye West": 380,
        "Travis Scott": 320,
        "J. Cole": 290,
        "Kendrick Lamar": 410,
    }
    print("\nHip-hop ranking:")
    print(rank_artists(hip_hop_plays))
    # expected: ['Drake', 'Kendrick Lamar', 'Kanye West', 'Travis Scott', 'J. Cole']

# ---- Part 4: Analysis Questions ----
# 1. find_smallest takes O(n) time, and selection sort calls it n times.
#    What is the overall running time?
#
#    ANSWER: Since find_smallest is O(n) and it is called once per element
#    (n times total), the overall running time is O(n) * O(n) = O(n^2).

#
# 2. On each pass, the copy shrinks: you check n elements, then n - 1,
#    then n - 2, and so on. On average you check about 1/2 * n elements
#    per pass. Why is the running time still written as O(n^2) rather
#    than O(1/2 * n^2)?
#
#    ANSWER: Big O notation describes the growth rate of an algorithm while
#    ignoring constant factors. 1/2 * n^2 is still n^2 multiplied by a
#    constant factor (1/2), and constants are dropped in big O notation.
#    The growth behavior is the same as n^2, so it simplifies to O(n^2).

#
# 3. Your implementation uses pop, which removes an element from the
#    middle of a list. Based on the array operation costs from Chapter 2,
#    what is the cost of that removal, and does it change the big O
#    running time of the sort?
#
#    ANSWER: Removing an element from the middle of a list costs O(n),
#    because all elements after the removed position must be shifted over
#    by one position to fill the gap. However, this does not change the
#    overall big O of the sort. The O(n^2) running time from repeatedly
#    calling find_smallest already dominates; adding more O(n) work per
#    pass (from pop) still results in O(n^2) overall, since the higher-order
#    term dominates the total running time.

# ---- Challenge (Optional): in-place selection sort ----
def selection_sort_in_place(arr):
    """
    Sorts arr in place (modifies the original list) by repeatedly
    finding the smallest remaining element and swapping it into
    its correct position.
    """
    for i in range(len(arr)):
        smallest_index = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[smallest_index]:
                smallest_index = j
        arr[i], arr[smallest_index] = arr[smallest_index], arr[i]
    return arr

# Advantage of in-place sorting: it uses O(1) extra space (aside from a
# few index variables), since it never builds a second list or maintains
# a separate copy. This is especially important for large datasets where
# memory is constrained.

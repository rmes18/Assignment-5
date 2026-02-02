# 🧪 Performance Lab – Test, Analyze, Optimize


# 🔍 Problem 1: Find Most Frequent Element
# Given a list of integers, return the value that appears most frequently.
# If there's a tie, return any of the most frequent.

def most_frequent(numbers):
    freq = {}
    max_count = 0
    most_freq = None

    for num in numbers:
        freq[num] = freq.get(num, 0) + 1
        if freq[num] > max_count:
            max_count = freq[num]
            most_freq = num

    return most_freq


"""
Time and Space Analysis for problem 1:
- Best-case: O(n) — must traverse the entire list to count occurrences.
- Worst-case: O(n) — dictionary operations are O(1) on average, so total is linear.
- Average-case: O(n) — depends on number of elements, still requires full traversal.
- Space complexity: O(n) — dictionary stores counts for each unique element.
- Why this approach? Using a hash map allows counting in one pass without sorting.
- Could it be optimized? Time complexity is optimal; sorting would increase time to O(n log n).
"""


# 🔍 Problem 2: Remove Duplicates While Preserving Order
def remove_duplicates(nums):
    seen = set()
    result = []

    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)

    return result


"""
Time and Space Analysis for problem 2:
- Best-case: O(n) — all elements unique, still traverse once.
- Worst-case: O(n) — all elements duplicates, still traverse once.
- Average-case: O(n) — set lookup is O(1) on average.
- Space complexity: O(n) — set stores seen elements and result list stores output.
- Why this approach? Preserves original order while removing duplicates efficiently.
- Could it be optimized? If order didn't matter, sorting could be used but would increase time complexity.
"""


# 🔍 Problem 3: Return All Pairs That Sum to Target
# OPTIMIZED VERSION (Original naive solution would be O(n^2) using nested loops)

def find_pairs(nums, target):
    seen = set()
    pairs = set()

    for num in nums:
        complement = target - num
        if complement in seen:
            pairs.add(tuple(sorted((num, complement))))
        seen.add(num)

    return list(pairs)


"""
Time and Space Analysis for problem 3:
- Best-case: O(n) — complements found early, set lookup O(1).
- Worst-case: O(n) — must traverse entire list once.
- Average-case: O(n) — hash set operations dominate.
- Space complexity: O(n) — store seen values and resulting pairs.
- Why this approach? Avoids nested loops and ensures unique pairs.
- Could it be optimized? This is optimal for unsorted input.
- Optimization note: Original nested-loop approach was O(n^2); using a hash set reduces it to O(n).
"""


# 🔍 Problem 4: Simulate List Resizing (Amortized Cost)
def add_n_items(n):
    capacity = 1
    size = 0
    arr = [None] * capacity

    for i in range(n):
        if size == capacity:
            capacity *= 2
            new_arr = [None] * capacity
            for j in range(size):
                new_arr[j] = arr[j]
            arr = new_arr
            print(f"Resized array to capacity {capacity} at index {i}")

        arr[size] = i
        size += 1


"""
Time and Space Analysis for problem 4:
- When do resizes happen? When size equals capacity.
- Worst-case for a single append: O(n) — copying all existing elements.
- Amortized time per append: O(1) — resizing happens exponentially less often.
- Space complexity: O(n) — array grows proportional to number of elements.
- Why does doubling reduce cost? Total copy operations form a geometric series summing to O(n).
"""


# 🔍 Problem 5: Compute Running Totals
def running_total(nums):
    totals = []
    current_sum = 0

    for num in nums:
        current_sum += num
        totals.append(current_sum)

    return totals


"""
Time and Space Analysis for problem 5:
- Best-case: O(n) — must process each element.
- Worst-case: O(n)
- Average-case: O(n)
- Space complexity: O(n) — new list stores running totals.
- Why this approach? Single-pass accumulation is simple and efficient.
- Could it be optimized? Space could be reduced to O(1) if modifying the input list in place.
"""


# =========================
# ✅ TEST CASES (REQUIRED)
# =========================

if __name__ == "__main__":
    # Problem 1 Tests
    print("Problem 1 Tests:")
    print(most_frequent([1, 3, 2, 3, 4, 1, 3]))  # Expected: 3
    print(most_frequent([5, 5, 2, 2, 5]))        # Expected: 5
    assert most_frequent([1, 1, 2, 3]) == 1

    # Problem 2 Tests
    print("\nProblem 2 Tests:")
    print(remove_duplicates([4, 5, 4, 6, 5, 7]))  # Expected: [4, 5, 6, 7]
    print(remove_duplicates([]))                 # Expected: []
    assert remove_duplicates([1, 1, 2, 3, 2]) == [1, 2, 3]

    # Problem 3 Tests
    print("\nProblem 3 Tests:")
    print(find_pairs([1, 2, 3, 4], 5))            # Expected pairs (1,4) and (2,3)
    print(find_pairs([2, 7, 11, 15], 9))          # Expected (2,7)

    # Problem 4 Test
    print("\nProblem 4 Test:")
    add_n_items(10)

    # Problem 5 Tests
    print("\nProblem 5 Tests:")
    print(running_total([1, 2, 3, 4]))            # Expected: [1, 3, 6, 10]
    print(running_total([]))                      # Expected: []
    assert running_total([1, 2, 3]) == [1, 3, 6]

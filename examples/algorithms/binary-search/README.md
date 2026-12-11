# Binary Search

**Status:** Established  
**Current verdict:** Safe to keep for sorted, random-access sequences. Do not replace it just to use a more fashionable method.

## What problem does it solve?

Find a target in a sequence that is already sorted. Instead of checking every item, inspect the middle and discard half of the remaining search interval.

**Precondition:** the sequence must be sorted using the same ordering as the comparison. The current implementation expects indexable values.

## Example 1 — find a student ID

Sorted IDs: `[11, 18, 24, 31, 42, 57, 63]`; target: `42`.

| Step | left | right | mid | value | Decision |
|---|---:|---:|---:|---:|---|
| 1 | 0 | 6 | 3 | 31 | 42 is larger; search right |
| 2 | 4 | 6 | 5 | 57 | 42 is smaller; search left |
| 3 | 4 | 4 | 4 | 42 | Found at index 4 |

The search takes three comparisons here, rather than up to seven linear checks.

## Example 2 — missing key

Sequence: `[2, 5, 8, 12, 16, 23]`; target: `7`.

The interval keeps shrinking until `left > right`. The implementation returns `-1`. This is a normal "not found" result, not an error.

## Example 3 — production use: versioned configuration

A service stores configuration snapshots sorted by effective timestamp. Binary search finds the latest snapshot whose timestamp is not later than a request time. In production, use a **rightmost-≤ (upper-bound minus one)** variant rather than an arbitrary exact-match search.

## Example 4 — duplicate values

For `[1, 2, 2, 2, 4]`, exact binary search may return any matching `2`. If the requirement is the first or last duplicate, implement lower-bound or upper-bound. Do not rely on the exact-match function for that requirement.

## Complexity and limits

- Time: O(log n) comparisons.
- Extra space: O(1) for this iterative implementation.
- Sorting cost is not included. If data changes frequently, maintaining sorted order may cost more than searching saves.
- Linked lists do not provide O(1) indexed access; binary search is usually the wrong choice there.

## Alternatives: can we do better?

| Situation | Better fit |
|---|---|
| Unsorted small collection | Linear search; no sorting cost |
| Sorted array, exact lookup | Current binary search |
| Sorted array, duplicates/ranges | Lower-bound and upper-bound |
| Hash-based exact lookup, frequent updates | Hash table; expected O(1), but no ordering/range queries |
| Huge sorted data on disk | B-tree/B+ tree or database index; avoid random disk probes |

## Is the current implementation safe for now?

**Yes, for its documented contract.** It uses an overflow-safe midpoint expression and terminates on empty/missing inputs. It does not validate that input is sorted, and it does not define first-duplicate semantics. Those are caller preconditions, not reasons to replace the core algorithm.

Before expanding it, add tests for empty input, one item, first/last item, missing values below and above the range, duplicates, and custom comparable values. Add dedicated lower-bound/upper-bound functions when those use cases are needed.

## Runnable example

```python
from dsa_mastery.algorithms import binary_search

ids = [11, 18, 24, 31, 42, 57, 63]
print(binary_search(ids, 42))  # 4
print(binary_search(ids, 7))   # -1
```

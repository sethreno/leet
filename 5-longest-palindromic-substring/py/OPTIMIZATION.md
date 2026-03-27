# Optimization Report: `longestPalindrome`

## Profiling Summary

| Line | Operation | % Time | Hits |
|------|-----------|--------|------|
| 24 | `right[::-1]` — reverse slice | **27.0%** | 8,021,200 |
| 23 | `right = s[...]` — right slice | 17.5% | 8,021,200 |
| 22 | `left = s[...]` — left slice | 15.9% | 8,021,200 |
| 26 | `left.startswith(right_rev)` | 15.5% | 8,021,200 |
| 29 | `i += 1` | 11.9% | 8,020,700 |

**Root cause:** The inner loop runs ~8M iterations across 500 calls. On each iteration, three new string objects are allocated (two slices + one reversal) and then immediately discarded. The algorithm is O(n²) in time and O(n) in allocations per iteration.

---

## Option 1: Avoid String Allocation — Compare by Index

The entire cost of lines 22–24 comes from building substrings just to compare them.
Replace `left.startswith(right_rev)` with a direct index comparison:

```python
class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        best_start, best_end = 0, 0

        for center in range(2 * n - 1):
            # odd-length: center on a character
            # even-length: center between two characters
            lo = center // 2
            hi = lo + (center % 2)

            while lo >= 0 and hi < n and s[lo] == s[hi]:
                lo -= 1
                hi += 1

            if hi - lo - 1 > best_end - best_start:
                best_start = lo + 1
                best_end = hi

        return s[best_start:best_end]
```

**Why it's faster:** No string objects are created in the hot loop — only integer comparisons and increments. The algorithm is still O(n²) worst-case but with a constant ~10x smaller than the current approach.

---

## Option 2: Expand Around Center (cleaner version of Option 1)

Same idea, split into a helper to make odd/even expansion explicit:

```python
class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        best = (0, 1)  # (start, end)

        def expand(lo: int, hi: int) -> tuple[int, int]:
            while lo >= 0 and hi < n and s[lo] == s[hi]:
                lo -= 1
                hi += 1
            return lo + 1, hi  # exclusive end

        for i in range(n):
            for start, end in (expand(i, i), expand(i, i + 1)):
                if end - start > best[1] - best[0]:
                    best = (start, end)

        return s[best[0]:best[1]]
```

---

## Option 3: Manacher's Algorithm — O(n)

The asymptotically optimal solution. Uses the symmetry of already-discovered palindromes to skip re-checking characters, reducing worst-case from O(n²) to O(n).

Works on a transformed string `#a#b#a#` to handle odd/even lengths uniformly.

```python
class Solution:
    def longestPalindrome(self, s: str) -> str:
        # Transform: "abc" -> "#a#b#c#"
        t = "#" + "#".join(s) + "#"
        n = len(t)
        p = [0] * n  # p[i] = radius of palindrome centered at i
        center = right = 0

        for i in range(n):
            if i < right:
                mirror = 2 * center - i
                p[i] = min(right - i, p[mirror])

            # Expand around i
            lo, hi = i - p[i] - 1, i + p[i] + 1
            while lo >= 0 and hi < n and t[lo] == t[hi]:
                p[i] += 1
                lo -= 1
                hi += 1

            # Update center window
            if i + p[i] > right:
                center, right = i, i + p[i]

        # Find the maximum radius
        max_i = max(range(n), key=lambda i: p[i])
        start = (max_i - p[max_i]) // 2
        return s[start: start + p[max_i]]
```

---

## Comparison

| Approach | Time Complexity | Allocations per step | Relative speed |
|---|---|---|---|
| Current | O(n²) | 3 strings | baseline |
| Expand around center | O(n²) | 0 | ~10× faster |
| Manacher's | **O(n)** | 0 | ~n× faster |

For `n = 1000` (the constraint max), expand-around-center is the practical sweet spot: dramatically faster than the current approach with far less code complexity than Manacher's. Manacher's matters at `n = 10⁶+`.

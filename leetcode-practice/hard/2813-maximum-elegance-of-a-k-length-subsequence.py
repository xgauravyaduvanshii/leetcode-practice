# LeetCode 2813. Maximum Elegance of a K-Length Subsequence — Hard
# https://leetcode.com/problems/maximum-elegance-of-a-k-length-subsequence/
# Submission 2211243794 — Accepted, Python3
#
# My thinking: I take the k highest-profit items, then
# improve the set by swapping out duplicate-category
# items for the best unused items of new categories.
# Each swap trades a little profit for a new distinct
# category, and the elegance is profit plus the square
# of the category count.

from typing import List


class Solution:
    def findMaximumElegance(self, items: List[List[int]], k: int) -> int:
        items.sort(key=lambda x: -x[0])
        chosen = items[:k]
        total = sum(p for p, c in chosen)
        cats = set(c for p, c in chosen)
        ans = total + len(cats) ** 2
        dup = []
        for p, c in chosen:
            dup.append((p, c))
        seen = set()
        dup = []
        for p, c in chosen:
            if c in seen:
                dup.append(p)
            else:
                seen.add(c)
        rest = []
        for p, c in items[k:]:
            if c not in seen:
                rest.append((p, c))
        rest.sort(key=lambda x: -x[0])
        dup.sort()
        i = 0
        for p, c in rest:
            if i >= len(dup):
                break
            total += p - dup[i]
            i += 1
            seen.add(c)
            ans = max(ans, total + len(seen) ** 2)
        return ans

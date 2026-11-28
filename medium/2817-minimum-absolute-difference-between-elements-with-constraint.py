# LeetCode 2817. Minimum Absolute Difference Between Elements With Constraint — Medium
# https://leetcode.com/problems/minimum-absolute-difference-between-elements-with-constraint/
# Submission 2205320522 — Accepted, Python3
#
# My thinking: sweep i from left to right, inserting
# nums[i-x] into the candidate pool as it becomes far enough
# away. The pool is kept in a Fenwick tree over the
# coordinate-compressed values, so the predecessor and
# successor of nums[i] among eligible elements are found in
# O(log n); an equal value already in the pool means a
# difference of 0, and otherwise the closer of the two gives
# the best pair for this i. Inserting before querying also
# handles x = 0 (the element pairs with itself for a
# difference of 0).
class Solution:
    def minAbsoluteDifference(self, nums: list[int], x: int) -> int:
        comp = sorted(set(nums))
        rank = {v: i + 1 for i, v in enumerate(comp)}
        size = len(comp)
        bit = [0] * (size + 1)

        def add(i: int, d: int) -> None:
            while i <= size:
                bit[i] += d
                i += i & -i

        def pref(i: int) -> int:
            s = 0
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s

        def kth(k: int) -> int:
            idx = 0
            pw = 1 << size.bit_length()
            while pw:
                nxt = idx + pw
                if nxt <= size and bit[nxt] < k:
                    k -= bit[nxt]
                    idx = nxt
                pw >>= 1
            return idx + 1

        ans = 10 ** 18
        total = 0
        for i, v in enumerate(nums):
            if i >= x:
                add(rank[nums[i - x]], 1)
                total += 1
            if total == 0:
                continue
            r = rank[v]
            less = pref(r - 1)
            le = pref(r)
            if le > less:
                return 0
            if less > 0:
                ans = min(ans, v - comp[kth(less) - 1])
            if le < total:
                ans = min(ans, comp[kth(le + 1) - 1] - v)
            if ans == 0:
                return 0
        return ans

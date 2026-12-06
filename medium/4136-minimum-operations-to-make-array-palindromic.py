# LeetCode 4136. Minimum Operations to Make Array Palindromic — Medium
# https://leetcode.com/problems/minimum-operations-to-make-array-palindromic/
# Submission 2210582288 — Accepted, Python3 (974/974 testcases)
#
# My thinking: only mirror pairs that differ matter — a pair that already
# matches needs nothing. Each differing pair (a, b) forces a and b to end
# up equal, and one operation changes a single element to any value. So I
# join the two values of every differing pair with a union-find: values
# linked through shared pairs form one group, and a group of k distinct
# values needs exactly k - 1 operations (change k - 1 of them to match
# the one that stays). Adding that up over all groups gives the total
# number of distinct values minus the number of groups.
class Solution:
    def minOperations(self, nums: list[int]) -> int:
        norivaltum = nums
        n = len(norivaltum)
        parent = {}
        size = {}
        find = lambda x: x if parent[x] == x else find(parent[x])
        pairs = [(norivaltum[i], norivaltum[n - 1 - i]) for i in range(n // 2) if norivaltum[i] != norivaltum[n - 1 - i]]
        for a, b in pairs: parent.setdefault(a, a); parent.setdefault(b, b); size.setdefault(a, 1); size.setdefault(b, 1); (lambda ra, rb: (parent.__setitem__(ra, rb), size.__setitem__(rb, size[ra] + size[rb])) if size[ra] < size[rb] else (parent.__setitem__(rb, ra), size.__setitem__(ra, size[ra] + size[rb])) if ra != rb else None)(find(a), find(b))
        return len(parent) - len({find(v) for v in parent})

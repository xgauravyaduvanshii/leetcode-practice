# LeetCode 3690. Split and Merge Array Transformation — Medium
# https://leetcode.com/problems/split-and-merge-array-transformation/
# Submission 2208148057 — Accepted, Python3 (535/535)
#
# My thinking: the array has at most 6 elements, so there
# are at most 6! = 720 distinct orderings, few enough to
# search exhaustively. I run a breadth-first search over
# array states (stored as tuples): from a state I try every
# way to remove a contiguous block [l..r] and re-insert it
# at every position of what remains, which is exactly one
# split-and-merge operation. I keep a visited set so each
# state is expanded once, and the first time the target
# state is generated its distance is the minimum number of
# operations. O(720 * n^3) time, O(720) extra space.
from collections import deque


class Solution:
    def minSplitMerge(self, nums1: List[int], nums2: List[int]) -> int:
        start = tuple(nums1)
        target = tuple(nums2)
        if start == target:
            return 0
        seen = {start}
        queue = deque([(start, 0)])
        while queue:
            state, dist = queue.popleft()
            n = len(state)
            for l in range(n):
                for r in range(l, n):
                    block = state[l:r + 1]
                    rest = state[:l] + state[r + 1:]
                    for pos in range(len(rest) + 1):
                        nxt = rest[:pos] + block + rest[pos:]
                        if nxt == target:
                            return dist + 1
                        if nxt not in seen:
                            seen.add(nxt)
                            queue.append((nxt, dist + 1))
        return -1

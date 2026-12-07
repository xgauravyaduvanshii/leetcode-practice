# LeetCode 2791. Count Paths That Can Form a Palindrome in a Tree — Hard
# https://leetcode.com/problems/count-paths-that-can-form-a-palindrome-in-a-tree/
# Submission 2211238808 — Accepted, Python3
#
# My thinking: I walk the tree keeping a 26-bit mask of
# letter parity on the root path. A path can form a
# palindrome when its mask has zero or one bits set, so
# for each node I count earlier masks equal to mine or
# differing in exactly one bit.

from typing import List


class Solution:
    def countPalindromePaths(self, parent: List[int], s: str) -> int:
        n = len(parent)
        g = [[] for _ in range(n)]
        for i in range(1, n):
            g[parent[i]].append(i)
        ans = 0
        cnt = {0: 1}
        stack = [(0, 0)]
        while stack:
            u, mask = stack.pop()
            for v in g[u]:
                nmask = mask ^ (1 << (ord(s[v]) - 97))
                ans += cnt.get(nmask, 0)
                for b in range(26):
                    ans += cnt.get(nmask ^ (1 << b), 0)
                cnt[nmask] = cnt.get(nmask, 0) + 1
                stack.append((v, nmask))
        return ans

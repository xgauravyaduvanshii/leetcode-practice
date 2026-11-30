# LeetCode 3208. Alternating Groups II — Medium
# https://leetcode.com/problems/alternating-groups-ii/
# Submission 2206768332 — Accepted, Python3
#
# My thinking: a group is a length-k circular window with no
# two equal neighbours. Extend the array by its first k - 1
# elements so every circular window appears linearly, then
# track the length of the current alternating run; a window
# ending at i counts when the run reaching i is at least k.

from typing import List


class Solution:
    def numberOfAlternatingGroups(self, colors: List[int], k: int) -> int:
        n = len(colors)
        extended = colors + colors[:k - 1]
        count = 0
        run = 1
        for i in range(1, len(extended)):
            if extended[i] != extended[i - 1]:
                run += 1
            else:
                run = 1
            if i >= k - 1 and run >= k:
                count += 1
        return count

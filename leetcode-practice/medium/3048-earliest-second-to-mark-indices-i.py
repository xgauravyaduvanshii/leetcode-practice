# LeetCode 3048. Earliest Second to Mark Indices I — Medium
# https://leetcode.com/problems/earliest-second-to-mark-indices-i/
# Submission 2206402095 — Accepted, Python3
#
# My thinking: the answer is monotone in the deadline, so I binary
# search the earliest second T that works. For a fixed T, each index
# should be marked at its last appearance in changeIndices within
# the first T seconds — that leaves the most time for its
# decrements. Then I process the indices in order of that last
# appearance: everything that must be finished by the time index i
# is marked is its own nums[i] decrements plus one mark, plus the
# same for every index marked no later than i, and that total must
# fit inside its last appearance second. If some index never appears
# in the first T seconds, T is impossible.

from typing import List


class Solution:
    def earliestSecondToMarkIndices(self, nums: List[int], changeIndices: List[int]) -> int:
        n, m = len(nums), len(changeIndices)

        def feasible(t: int) -> bool:
            last = [-1] * n
            for s in range(t):
                last[changeIndices[s] - 1] = s + 1
            if -1 in last:
                return False
            time = 0
            for i in sorted(range(n), key=lambda i: last[i]):
                time += nums[i] + 1
                if time > last[i]:
                    return False
            return True

        lo, hi, ans = 1, m, -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if feasible(mid):
                ans, hi = mid, mid - 1
            else:
                lo = mid + 1
        return ans

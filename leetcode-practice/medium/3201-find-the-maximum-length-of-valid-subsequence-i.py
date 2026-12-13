# LeetCode 3201. Find the Maximum Length of Valid Subsequence I — Medium
# https://leetcode.com/problems/find-the-maximum-length-of-valid-subsequence-i/
# Submission 2206764222 — Accepted, Python3
#
# My thinking: a valid subsequence is either all one parity,
# or parities strictly alternating. The all-same-parity case is
# just the larger parity count. For the alternating case, try
# both starting parities and greedily take the next element of
# the expected parity — greedy is optimal because taking an
# earlier matching element never hurts. The answer is the best
# of the three.

from typing import List


class Solution:
    def maximumLength(self, nums: List[int]) -> int:
        cnt = [0, 0]
        for x in nums:
            cnt[x & 1] += 1
        ans = max(cnt)
        for start in (0, 1):
            expect = start
            cur = 0
            for x in nums:
                if (x & 1) == expect:
                    cur += 1
                    expect ^= 1
            ans = max(ans, cur)
        return ans

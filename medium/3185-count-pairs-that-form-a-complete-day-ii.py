# LeetCode 3185. Count Pairs That Form a Complete Day II — Medium
# https://leetcode.com/problems/count-pairs-that-form-a-complete-day-ii/
# Submission 2206756372 — Accepted, Python3
#
# My thinking: a pair forms a complete day when the hours sum
# to a multiple of 24, which depends only on the remainders mod
# 24. Count the remainders, then pair remainder 0 with itself,
# 12 with itself (both self-complementary), and each r in 1..11
# with 24 - r. Each unordered pair is counted once.

from typing import List


class Solution:
    def countCompleteDayPairs(self, hours: List[int]) -> int:
        cnt = [0] * 24
        for h in hours:
            cnt[h % 24] += 1
        ans = cnt[0] * (cnt[0] - 1) // 2 + cnt[12] * (cnt[12] - 1) // 2
        for r in range(1, 12):
            ans += cnt[r] * cnt[24 - r]
        return ans

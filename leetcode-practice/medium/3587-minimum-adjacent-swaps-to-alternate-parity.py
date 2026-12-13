# LeetCode 3587. Minimum Adjacent Swaps to Alternate Parity — Medium
# https://leetcode.com/problems/minimum-adjacent-swaps-to-alternate-parity/
# Submission 2207842466 — Accepted, Python3 (976/976)
#
# My thinking: a valid arrangement alternates parity, so the
# counts of evens and odds can differ by at most 1 — otherwise
# the answer is -1. There are only two patterns to try: evens on
# the even indices, or odds on the even indices. A pattern is
# feasible exactly when that parity's count equals the number of
# even indices, (n + 1) // 2. For a feasible pattern, the cheapest
# way to place its numbers is to match them to the target even
# indices in order (crossing matches never help), and each
# adjacent swap moves one number by one position, so the cost is
# the sum of |current index - target index| over the matched
# pairs. I take the smaller cost over the feasible patterns.
# O(n) time, O(n) space.
from typing import List


class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        n = len(nums)
        evens = [i for i, x in enumerate(nums) if x % 2 == 0]
        odds = [i for i, x in enumerate(nums) if x % 2 == 1]
        if abs(len(evens) - len(odds)) > 1:
            return -1

        def cost(positions):
            # Match the k-th number of this parity to the k-th even
            # index (0, 2, 4, ...); adjacent swaps add up exactly.
            return sum(abs(p - 2 * t) for t, p in enumerate(positions))

        even_slots = (n + 1) // 2
        ans = None
        if len(evens) == even_slots:
            ans = cost(evens)
        if len(odds) == even_slots:
            c = cost(odds)
            ans = c if ans is None else min(ans, c)
        return -1 if ans is None else ans

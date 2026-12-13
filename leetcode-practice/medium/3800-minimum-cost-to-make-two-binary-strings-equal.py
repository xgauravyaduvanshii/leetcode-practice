# LeetCode 3800. Minimum Cost to Make Two Binary Strings Equal — Medium
# https://leetcode.com/problems/minimum-cost-to-make-two-binary-strings-equal/
# Submission 2208558129 — Accepted, Python3 (783/783)
#
# My thinking: only the mismatched positions matter. Count a = the
# positions where s has '0' and t has '1', and b = the reverse. Pair
# up min(a, b) of them: each pair is fixed by one swap inside a
# string, or by two flips — take the cheaper. The leftover |a - b|
# mismatches all point the same way; two of them are fixed by one
# cross swap plus one swap, or by two flips — again the cheaper.
# A single leftover mismatch needs one flip.
class Solution:
    def minimumCost(self, s: str, t: str, flipCost: int, swapCost: int, crossCost: int) -> int:
        a = b = 0
        for cs, ct in zip(s, t):
            if cs == '0' and ct == '1':
                a += 1
            elif cs == '1' and ct == '0':
                b += 1
        p = min(a, b)
        ans = p * min(swapCost, 2 * flipCost)
        a -= p
        b -= p
        r = abs(a - b)
        ans += (r // 2) * min(crossCost + swapCost, 2 * flipCost)
        if r % 2 == 1:
            ans += flipCost
        return ans

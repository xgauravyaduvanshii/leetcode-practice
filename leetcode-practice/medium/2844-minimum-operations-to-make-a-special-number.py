# LeetCode 2844. Minimum Operations to Make a Special Number — Medium
# https://leetcode.com/problems/minimum-operations-to-make-a-special-number/
# Submission 2205353346 — Accepted, Python3
#
# My thinking: a number is divisible by 25 exactly when it
# ends in 00, 25, 50 or 75. For each of those endings, take
# the rightmost occurrence of the last digit and the
# rightmost occurrence of the first digit before it; the
# deletions are the digits after the last one plus the
# digits between the two. If no ending can be formed,
# keeping a single 0 costs n - 1 deletions, and with no 0
# at all deleting everything leaves 0, costing n.
class Solution:
    def minimumOperations(self, num: str) -> int:
        n = len(num)
        ans = n
        for first, last in ("00", "25", "50", "75"):
            j = num.rfind(last)
            if j <= 0:
                continue
            i = num.rfind(first, 0, j)
            if i < 0:
                continue
            ans = min(ans, (n - 1 - j) + (j - 1 - i))
        if ans == n:
            ans = n - 1 if "0" in num else n
        return ans

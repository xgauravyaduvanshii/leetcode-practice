# LeetCode 4071. Minimum Rotations to Dial a Number II — Medium
# https://leetcode.com/problems/minimum-rotations-to-dial-a-number-ii/
# Submission 2209439830 — Accepted, Python3
#
# My thinking: dialing costs the circular distance min(d, 10-d)
# between consecutive digits, starting from 0. Reversing the suffix
# s[k..] keeps the suffix's internal transitions — the distance is
# symmetric, so reversing their order changes nothing — and only
# changes the step into the suffix: from prev -> digits[k] it becomes
# prev -> digits[n-1]. So for each k the cost is base - dist(prev,
# digits[k]) + dist(prev, last), and I take the minimum over k (and
# the no-reversal base cost).
class Solution:
    def minRotations(self, n: int, s: str) -> int:
        def dist(a: int, b: int) -> int:
            d = abs(a - b)
            return d if d <= 5 else 10 - d

        digits = [ord(ch) - 48 for ch in s]
        base = dist(0, digits[0])
        for i in range(1, n):
            base += dist(digits[i - 1], digits[i])
        ans = base
        last = digits[-1]
        for k in range(n):
            prev = digits[k - 1] if k > 0 else 0
            ans = min(ans, base - dist(prev, digits[k]) + dist(prev, last))
        return ans

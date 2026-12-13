# LeetCode 4126. Count Valid K-Distance Strings — Medium
# https://leetcode.com/problems/count-valid-k-distance-strings/
# Submission 2209529143 — Accepted, Python3
#
# My thinking: the first k characters are free, and each later
# character only has to differ from the character k places before
# it, so it has 25 choices. The count is 26^k * 25^(n-k) modulo
# 1,000,000,007.
class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        return pow(26, k, 1000000007) * pow(25, n - k, 1000000007) % 1000000007

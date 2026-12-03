# LeetCode 3751. Total Waviness of Numbers in Range I — Medium
# https://leetcode.com/problems/total-waviness-of-numbers-in-range-i/
# Submission 2208397204 — Accepted, Python3 (1029/1029)
#
# My thinking: a number's waviness is just the count of its
# middle digits that are strictly higher than both neighbours
# (a peak) or strictly lower than both (a valley), so I walk
# every number in the range, look at each interior digit
# against its two neighbours, and add one for each peak or
# valley I find.
class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        total = 0
        for n in range(num1, num2 + 1):
            s = str(n)
            for i in range(1, len(s) - 1):
                if (s[i] > s[i - 1] and s[i] > s[i + 1]) or (s[i] < s[i - 1] and s[i] < s[i + 1]):
                    total += 1
        return total

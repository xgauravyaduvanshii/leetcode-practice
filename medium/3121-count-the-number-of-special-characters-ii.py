# LeetCode 3121. Count the Number of Special Characters II — Medium
# https://leetcode.com/problems/count-the-number-of-special-characters-ii/
# Submission 2206707714 — Accepted, Python3
#
# My thinking: a letter counts when every one of its lowercase
# occurrences comes before every one of its uppercase occurrences
# — equivalently, its last lowercase index is before its first
# uppercase index. One pass records the last lowercase position
# and the first uppercase position per letter, then each letter
# is checked once.


class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        first_upper = {}
        last_lower = {}
        for i, ch in enumerate(word):
            if ch.islower():
                last_lower[ch] = i
            else:
                c = ch.lower()
                if c not in first_upper:
                    first_upper[c] = i
        ans = 0
        for c, last in last_lower.items():
            if c in first_upper and last < first_upper[c]:
                ans += 1
        return ans

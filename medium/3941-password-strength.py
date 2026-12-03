# LeetCode 3941. Password Strength — Medium
# https://leetcode.com/problems/password-strength/
# Submission 2208917593 — Accepted, Python3 (800/800 testcases)
#
# My thinking: a character only counts the first time it appears, so
# I look at the distinct characters and add up what each one is worth:
# 1 for a lowercase letter, 2 for an uppercase letter, 3 for a digit,
# and 5 for a special character from "!@#$". One pass over the set of
# distinct characters gives the whole strength.


class Solution:
    def passwordStrength(self, password: str) -> int:
        total = 0
        for ch in set(password):
            if "a" <= ch <= "z":
                total += 1
            elif "A" <= ch <= "Z":
                total += 2
            elif "0" <= ch <= "9":
                total += 3
            else:  # one of ! @ # $
                total += 5
        return total

# LeetCode 4021. Minimum Operations to Make a Rotated Palindrome I — Medium
# https://leetcode.com/problems/minimum-operations-to-make-a-rotated-palindrome-i/
# Submission 2209284134 — Accepted, Python3
#
# My thinking: rotating left r times costs r operations, and after
# that rotation the string is fixed, so I only need the cheapest
# way to turn that rotated string into a palindrome. A mirrored
# pair of letters can be made equal by moving either one around
# the alphabet, which costs min(d, 26 - d) where d is their
# distance apart. I try every rotation r from 0 to n - 1, add the
# rotation cost to the palindrome-fixing cost of that rotation,
# and keep the minimum. Doubling the letter array lets each
# rotation read as a plain slice.
class Solution:
    def minOperations(self, s: str) -> int:
        n = len(s)
        a = [ord(c) - 97 for c in s]
        b = a + a
        return min(r + sum((d if d <= 13 else 26 - d) for i in range(n // 2) for d in [abs(b[r + i] - b[r + n - 1 - i])]) for r in range(n))

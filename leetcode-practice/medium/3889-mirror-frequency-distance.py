# LeetCode 3889. Mirror Frequency Distance — Medium
# https://leetcode.com/problems/mirror-frequency-distance/
# Submission 2208867917 — Accepted, Python3 (1000/1000)
#
# My thinking: a character and its mirror are always a fixed
# pair — a mirrors z, b mirrors y, and so on through the
# alphabet, and 0 mirrors 9, 1 mirrors 8, and so on through
# the digits — so there are 13 letter pairs and 5 digit pairs
# and no character is its own mirror. I count how often each
# character appears once, then for each pair I add the absolute
# difference of the two frequencies; counting each pair only
# once gives the answer. O(n) time, O(1) extra space.
from collections import Counter


class Solution:
    def mirrorFrequency(self, s: str) -> int:
        freq = Counter(s)
        total = 0
        for i in range(13):
            c = chr(ord("a") + i)
            m = chr(ord("z") - i)
            total += abs(freq[c] - freq[m])
        for i in range(5):
            c = chr(ord("0") + i)
            m = chr(ord("9") - i)
            total += abs(freq[c] - freq[m])
        return total

# LeetCode 3746. Minimum String Length After Balanced Removals — Medium
# https://leetcode.com/problems/minimum-string-length-after-balanced-removals/
# Submission 2208287407 — Accepted, Python3 (680/680)
#
# My thinking: removing a balanced substring never
# changes the difference between the counts of 'a'
# and 'b', so at least |count('a') - count('b')|
# characters must survive. And that bound is reachable:
# keep deleting an adjacent "ab" or "ba" pair until
# only one letter is left, which leaves exactly that
# many characters.
class Solution:
    def minLengthAfterRemovals(self, s: str) -> int: return abs(s.count('a') - s.count('b'))

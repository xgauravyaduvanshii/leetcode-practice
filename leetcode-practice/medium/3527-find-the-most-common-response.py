# LeetCode 3527. Find the Most Common Response — Medium
# https://leetcode.com/problems/find-the-most-common-response/
# Submission 2207673758 — Accepted, Python3 (783/783)
#
# My thinking: a response counts at most once per day, so turn each
# day's list into a set first and count how many days each response
# appears in. Then pick the response with the highest count, breaking
# ties by the lexicographically smallest string — a single pass over
# the counts with "larger count wins, equal count takes the smaller
# word" does both at once.
class Solution:
    def findCommonResponse(self, responses: List[List[str]]) -> str:
        counts = {}
        for day in responses:
            for r in set(day):
                counts[r] = counts.get(r, 0) + 1
        best = None
        best_count = -1
        for r, c in counts.items():
            if c > best_count or (c == best_count and r < best):
                best, best_count = r, c
        return best

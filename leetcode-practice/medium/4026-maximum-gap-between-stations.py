# LeetCode 4026. Maximum Gap Between Stations — Medium
# https://leetcode.com/problems/maximum-gap-between-stations/
# Submission 2209298916 — Accepted, Python3
#
# My thinking: the biggest gap must sit between some pair of
# consecutive workers i-1 and i. To stretch that one gap, seat
# workers 0..i-1 at the leftmost stations that match their skills
# and workers i..n-1 at the rightmost matching stations. So I
# precompute both greedy matchings — earliest by scanning the
# station string left to right, latest by scanning it right to
# left — and the answer is the largest latest[i] - earliest[i-1]
# over all splits i. A single worker has no gap, so the answer
# is 0 there.
class Solution:
    def maximumGap(self, skill: str, station: str) -> int:
        n = len(skill)
        if n == 1:
            return 0
        earliest = [0] * n
        j = 0
        for i, ch in enumerate(skill):
            while station[j] != ch:
                j += 1
            earliest[i] = j
            j += 1
        latest = [0] * n
        j = len(station) - 1
        for i in range(n - 1, -1, -1):
            while station[j] != skill[i]:
                j -= 1
            latest[i] = j
            j -= 1
        return max(latest[i] - earliest[i - 1] for i in range(1, n))

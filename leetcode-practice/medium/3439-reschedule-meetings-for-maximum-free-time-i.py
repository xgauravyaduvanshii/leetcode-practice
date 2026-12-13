# LeetCode 3439. Reschedule Meetings for Maximum Free Time I — Medium
# https://leetcode.com/problems/reschedule-meetings-for-maximum-free-time-i/
# Submission 2207366591 — Accepted, Python3

# My thinking:
# The free time is split into gaps: before the first meeting, between
# consecutive meetings, and after the last one. The order of the
# meetings must stay the same, so rescheduling k adjacent meetings
# just slides them together and merges the k+1 gaps around them into a
# single free block. Moving fewer meetings can only merge fewer gaps,
# so the answer is the largest sum of k+1 consecutive gaps, found with
# one sliding window over the gaps.

from typing import List


class Solution:
    def maxFreeTime(
        self, eventTime: int, k: int, startTime: List[int], endTime: List[int]
    ) -> int:
        n = len(startTime)
        gaps = [0] * (n + 1)
        gaps[0] = startTime[0]
        for i in range(1, n):
            gaps[i] = startTime[i] - endTime[i - 1]
        gaps[n] = eventTime - endTime[-1]
        window = sum(gaps[: k + 1])
        best = window
        for i in range(k + 1, n + 1):
            window += gaps[i] - gaps[i - k - 1]
            best = max(best, window)
        return best

# LeetCode 3440. Reschedule Meetings for Maximum Free Time II — Medium
# https://leetcode.com/problems/reschedule-meetings-for-maximum-free-time-ii/
# Submission 2207374026 — Accepted, Python3

# My thinking:
# The free time is split into gaps: before the first meeting, between
# consecutive meetings, and after the last one. Take one meeting out
# and its two neighbouring gaps join up. If the meeting can be parked
# in some other gap big enough to hold it, the freed block is the left
# gap + the meeting's own duration + the right gap. If no other gap
# fits it, the meeting can still slide within its own merged interval,
# pushed to one end, which frees just the left gap + the right gap.
# The trap is thinking the slide needs a neighbouring gap at least as
# large as the meeting — it does not, because sliding never moves the
# meeting out of its interval. I keep the three largest gaps, which is
# enough to find the biggest non-neighbouring gap for every meeting
# (at most two gaps are neighbours of any one meeting), and take the
# best freed block over all meetings.

from typing import List


class Solution:
    def maxFreeTime(
        self, eventTime: int, startTime: List[int], endTime: List[int]
    ) -> int:
        n = len(startTime)
        gaps = [0] * (n + 1)
        gaps[0] = startTime[0]
        for i in range(1, n):
            gaps[i] = startTime[i] - endTime[i - 1]
        gaps[n] = eventTime - endTime[-1]
        # Indices of the three largest gaps, biggest first.
        top = sorted(range(n + 1), key=lambda j: gaps[j], reverse=True)[:3]
        best = 0
        for i in range(n):
            d = endTime[i] - startTime[i]
            host = None
            for j in top:
                if j != i and j != i + 1:
                    host = gaps[j]
                    break
            if host is not None and host >= d:
                cand = gaps[i] + d + gaps[i + 1]
            else:
                cand = gaps[i] + gaps[i + 1]
            best = max(best, cand)
        return best

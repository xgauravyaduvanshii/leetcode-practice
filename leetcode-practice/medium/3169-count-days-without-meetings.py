# LeetCode 3169. Count Days Without Meetings — Medium
# https://leetcode.com/problems/count-days-without-meetings/
# Submission 2206748393 — Accepted, Python3
#
# My thinking: sort the meetings by start and sweep once,
# keeping the end of the merged busy stretch so far. The gap
# between the previous end and the next start is free days; the
# tail after the last meeting is free too. Overlapping meetings
# merge naturally because prev_end only ever grows.

from typing import List


class Solution:
    def countDays(self, days: int, meetings: List[List[int]]) -> int:
        meetings.sort()
        prev_end = 0
        free = 0
        for start, end in meetings:
            if start > prev_end + 1:
                free += start - prev_end - 1
            prev_end = max(prev_end, end)
        free += days - prev_end
        return free

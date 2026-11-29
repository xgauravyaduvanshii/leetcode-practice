# LeetCode 2895. Minimum Processing Time — Medium
# https://leetcode.com/problems/minimum-processing-time/
# Submission 2205970679 — Accepted, Python3
#
# My thinking: every processor runs 4 tasks, one after another,
# so a processor finishes at its own start time plus its longest
# task. To keep the slowest finish as early as possible I hand the
# 4 longest tasks to the earliest processor, the next 4 to the
# next, and so on — sort the processors ascending, the tasks
# descending, and take the largest start + longest-task sum.
from typing import List


class Solution:
    def minProcessingTime(self, processorTime: List[int], tasks: List[int]) -> int:
        processorTime.sort()
        tasks.sort(reverse=True)
        ans = 0
        for i, p in enumerate(processorTime):
            ans = max(ans, p + tasks[4 * i])
        return ans

# LeetCode 3709. Design Exam Scores Tracker — Medium
# https://leetcode.com/problems/design-exam-scores-tracker/
# Submission 2208191132 — Accepted, Python3 (771/771)
#
# My thinking: records arrive in strictly increasing time
# order, so I keep two parallel arrays — the record times
# and a prefix sum with prefix[0] = 0, where prefix[i] is
# the total score of the first i records. Recording an exam
# just appends its time and the running total. For a query
# [startTime, endTime] I binary-search the first time that
# is at least startTime and the last time that is at most
# endTime; if there is no such record the answer is 0,
# otherwise it is prefix[r + 1] - prefix[l], the sum of
# exactly the records inside the interval. O(log n) per
# query, O(n) extra space.
from bisect import bisect_left, bisect_right


class ExamTracker:

    def __init__(self):
        self.times = []
        self.prefix = [0]

    def record(self, time: int, score: int) -> None:
        self.times.append(time)
        self.prefix.append(self.prefix[-1] + score)

    def totalScore(self, startTime: int, endTime: int) -> int:
        left = bisect_left(self.times, startTime)
        right = bisect_right(self.times, endTime) - 1
        if left > right:
            return 0
        return self.prefix[right + 1] - self.prefix[left]

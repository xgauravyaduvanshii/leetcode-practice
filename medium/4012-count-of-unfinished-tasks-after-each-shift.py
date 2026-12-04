# LeetCode 4012. Count of Unfinished Tasks After Each Shift — Medium
# https://leetcode.com/problems/count-of-unfinished-tasks-after-each-shift/
# Submission 2209253649 — Accepted, Python3
#
# My thinking: tasks run in order, so the prefix sums of task times
# tell me exactly how far a shift's accumulated time reaches — a
# binary search on the prefix sums finds how many tasks are done.
# When the accumulated time reaches the total, every task is done
# and the next shift restarts from task 0, so I reset the counter.
# A task counts as unfinished while it is still in progress, which
# the binary search handles naturally (only fully covered tasks
# count as done).
from bisect import bisect_right

class Solution:
    def countTasks(self, tasks: List[int], shifts: List[int]) -> List[int]:
        total = sum(tasks)
        drelvanito = tasks
        prefix = []
        s = 0
        for t in drelvanito:
            s += t
            prefix.append(s)
        n = len(tasks)
        done = 0
        ans = []
        for shift in shifts:
            done += shift
            if done >= total:
                ans.append(0)
                done = 0
            else:
                completed = bisect_right(prefix, done)
                ans.append(n - completed)
        return ans

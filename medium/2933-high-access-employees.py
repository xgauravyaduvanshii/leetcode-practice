# LeetCode 2933. High-Access Employees — Medium
# https://leetcode.com/problems/high-access-employees/
# Submission 2206038527 — Accepted, Python3
#
# My thinking: for each employee I turn the "HHMM" times into
# minutes and sort them. Three accesses inside one hour means some
# three consecutive times in the sorted list span strictly less
# than 60 minutes, so I just check every window of three — the
# first one that fits marks the employee.
from collections import defaultdict
from typing import List


class Solution:
    def findHighAccessEmployees(self, access_times: List[List[str]]) -> List[str]:
        times = defaultdict(list)
        for name, t in access_times:
            minutes = int(t[:2]) * 60 + int(t[2:])
            times[name].append(minutes)
        ans = []
        for name, ts in times.items():
            ts.sort()
            for i in range(len(ts) - 2):
                if ts[i + 2] - ts[i] < 60:
                    ans.append(name)
                    break
        return ans

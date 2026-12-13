# LeetCode 3965. Finish Time of Tasks I — Medium
# https://leetcode.com/problems/finish-time-of-tasks-i/
# Submission 2208991583 — Accepted, Python3 (1002/1002 testcases)
#
# My thinking: the tasks form a tree rooted at 0, so I first list
# the tasks in preorder with a stack and then work through that
# list backwards, which visits every child before its parent. A
# leaf task finishes at its base time. For a parent I take the
# earliest and latest finish times among its children; its own
# duration is the spread between them plus its base time, and it
# finishes at latest plus that duration. The root's finish time
# is the answer.
from typing import List


class Solution:
    def finishTime(self, n: int, edges: List[List[int]], baseTime: List[int]) -> int:
        children = [[] for _ in range(n)]
        for u, v in edges:
            children[u].append(v)
        order = []
        stack = [0]
        while stack:
            u = stack.pop()
            order.append(u)
            for v in children[u]:
                stack.append(v)
        finish = [0] * n
        for u in reversed(order):
            if not children[u]:
                finish[u] = baseTime[u]
            else:
                earliest = min(finish[v] for v in children[u])
                latest = max(finish[v] for v in children[u])
                finish[u] = latest + (latest - earliest) + baseTime[u]
        return finish[0]

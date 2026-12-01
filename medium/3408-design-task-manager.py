# LeetCode 3408. Design Task Manager — Medium
# https://leetcode.com/problems/design-task-manager/
# Submission 2207308683 — Accepted, Python3

# My thinking:
# execTop always wants the highest priority, breaking ties by the
# highest taskId, so a heap keyed by (-priority, -taskId) hands it over
# at once. Edits and removals cannot reach into the heap cheaply, so
# I leave the old entries in place and remember the truth in a dict
# from taskId to (userId, priority): an edit just pushes a fresh heap
# entry, a removal just deletes the dict entry, and execTop pops and
# discards stale heap entries — ones whose task is gone or whose
# priority no longer matches the dict — until the top entry is live.
# Every operation is then a heap push or pop, O(log n).

import heapq
from typing import List


class TaskManager:

    def __init__(self, tasks: List[List[int]]):
        self.info = {}
        self.heap = []
        for userId, taskId, priority in tasks:
            self.add(userId, taskId, priority)

    def add(self, userId: int, taskId: int, priority: int) -> None:
        self.info[taskId] = (userId, priority)
        heapq.heappush(self.heap, (-priority, -taskId))

    def edit(self, taskId: int, newPriority: int) -> None:
        userId, _ = self.info[taskId]
        self.info[taskId] = (userId, newPriority)
        heapq.heappush(self.heap, (-newPriority, -taskId))

    def rmv(self, taskId: int) -> None:
        del self.info[taskId]

    def execTop(self) -> int:
        while self.heap:
            negP, negT = self.heap[0]
            taskId = -negT
            entry = self.info.get(taskId)
            if entry is not None and entry[1] == -negP:
                heapq.heappop(self.heap)
                del self.info[taskId]
                return entry[0]
            heapq.heappop(self.heap)
        return -1


# Your TaskManager object will be instantiated and called as such:
# obj = TaskManager(tasks)
# obj.add(userId,taskId,priority)
# obj.edit(taskId,newPriority)
# obj.rmv(taskId)
# param_4 = obj.execTop()

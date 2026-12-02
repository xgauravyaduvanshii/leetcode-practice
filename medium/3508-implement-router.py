# LeetCode 3508. Implement Router — Medium
# https://leetcode.com/problems/implement-router/
# Submission 2207555402 — Accepted, Python3 (753/753)
#
# My thinking: keep the packets in a FIFO deque plus a set of the
# (source, destination, timestamp) triples currently stored, so a
# duplicate add and an eviction are both O(1). For getCount, keep one
# timestamp list per destination; addPacket calls arrive in
# non-decreasing timestamp order, so each list stays sorted for free.
# Forwarding a packet only moves that destination's head pointer
# forward instead of deleting from the list, and getCount then binary
# searches just the live suffix [head, end) for the [startTime,
# endTime] window. Eviction on a full router is just a forwardPacket.
from bisect import bisect_left, bisect_right
from collections import deque


class Router:
    def __init__(self, memoryLimit: int):
        self.limit = memoryLimit
        self.q = deque()
        self.seen = set()
        self.dest_ts = {}
        self.dest_head = {}

    def addPacket(self, source: int, destination: int, timestamp: int) -> bool:
        key = (source, destination, timestamp)
        if key in self.seen:
            return False
        if len(self.q) == self.limit:
            self.forwardPacket()
        self.seen.add(key)
        self.q.append(key)
        if destination not in self.dest_ts:
            self.dest_ts[destination] = []
            self.dest_head[destination] = 0
        self.dest_ts[destination].append(timestamp)
        return True

    def forwardPacket(self) -> List[int]:
        if not self.q:
            return []
        s, d, t = self.q.popleft()
        self.seen.discard((s, d, t))
        self.dest_head[d] += 1
        return [s, d, t]

    def getCount(self, destination: int, startTime: int, endTime: int) -> int:
        if destination not in self.dest_ts:
            return 0
        lst = self.dest_ts[destination]
        head = self.dest_head[destination]
        return bisect_right(lst, endTime, head) - bisect_left(lst, startTime, head)

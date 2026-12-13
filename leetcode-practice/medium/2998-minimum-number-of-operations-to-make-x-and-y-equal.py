# LeetCode 2998. Minimum Number of Operations to Make X and Y Equal — Medium
# https://leetcode.com/problems/minimum-number-of-operations-to-make-x-and-y-equal/
# Submission 2206275940 — Accepted, Python3
#
# My thinking: this is a shortest path on numbers, so I search
# breadth-first from x. From any value I can go up or down by 1,
# or divide by 5 or 11 when it divides evenly. If y is above x I
# just climb up, and the answer is y - x. Otherwise I cap the
# search at x + (x - y), because going any higher than that can
# only add extra steps on the way back down; the first time the
# search reaches y, its distance is the fewest operations.

from collections import deque


class Solution:
    def minimumOperationsToMakeEqual(self, x: int, y: int) -> int:
        from collections import deque
        if x == y:
            return 0
        if y > x:
            return y - x
        U = x + (x - y)
        q = deque([x])
        dist = {x: 0}
        while q:
            v = q.popleft()
            d = dist[v]
            nxt = [v - 1, v + 1]
            if v % 11 == 0:
                nxt.append(v // 11)
            if v % 5 == 0:
                nxt.append(v // 5)
            for nb in nxt:
                if nb == y:
                    return d + 1
                if 1 <= nb <= U and nb not in dist:
                    dist[nb] = d + 1
                    q.append(nb)
        return x - y

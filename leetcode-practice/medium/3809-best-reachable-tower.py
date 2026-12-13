# LeetCode 3809. Best Reachable Tower — Medium
# https://leetcode.com/problems/best-reachable-tower/
# Submission 2208565846 — Accepted, Python3 (1001/1001)
#
# My thinking: a tower counts only if its Manhattan distance from the
# center is within the radius, so I walk through all the towers once
# and keep the best reachable one seen so far. A tower replaces the
# current best when its quality is higher, or when the quality ties
# and its coordinates are lexicographically smaller. If nothing is
# reachable, the answer is [-1, -1].
class Solution:
    def bestTower(self, towers: List[List[int]], center: List[int], radius: int) -> List[int]:
        best = None
        best_q = -1
        cx, cy = center
        for x, y, q in towers:
            if abs(x - cx) + abs(y - cy) <= radius:
                if q > best_q or (q == best_q and (best is None or [x, y] < best)):
                    best_q = q
                    best = [x, y]
        return best if best is not None else [-1, -1]

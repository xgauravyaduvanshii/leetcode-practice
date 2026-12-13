# LeetCode 3613. Minimize Maximum Component Cost — Medium
# https://leetcode.com/problems/minimize-maximum-component-cost/
# Submission 2207970955 — Accepted, Python3 (663/663)
#
# My thinking: removing edges can only split components, never
# merge them, so for a candidate limit X the question is whether
# keeping only the edges of weight at most X leaves at most k
# components — each such component then costs at most X. That
# test is monotone in X (a bigger limit keeps more edges, so
# components only shrink in number), so I binary-search the
# smallest feasible X over the sorted distinct edge weights.
# Keeping an edge costs nothing extra here: a union-find over
# the kept edges counts the components. If k >= n every node
# can stand alone and the answer is 0. O(E log E) time for the
# sort plus O(E log E * alpha(n)) for the search, O(n + E) space.
class Solution:
    def minCost(self, n: int, edges: list[list[int]], k: int) -> int:
        if k >= n:
            return 0
        weights = sorted({w for _, _, w in edges})

        def feasible(limit: int) -> bool:
            parent = list(range(n))

            def find(x: int) -> int:
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x

            comps = n
            for u, v, w in edges:
                if w > limit:
                    continue
                ru, rv = find(u), find(v)
                if ru != rv:
                    parent[ru] = rv
                    comps -= 1
                    if comps <= k:
                        return True
            return comps <= k

        lo, hi = 0, len(weights) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if feasible(weights[mid]):
                hi = mid
            else:
                lo = mid + 1
        return weights[lo]

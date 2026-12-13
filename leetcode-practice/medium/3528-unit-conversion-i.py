# LeetCode 3528. Unit Conversion I — Medium
# https://leetcode.com/problems/unit-conversion-i/
# Submission 2207677697 — Accepted, Python3 (744/744)
#
# My thinking: the n - 1 conversions form a tree, and unit 0 reaches
# every other unit through exactly one chain of conversions, so just
# walk outward from unit 0. Build a directed adjacency list
# (source -> target with its factor) and do a stack-based traversal:
# a unit's answer is its parent's answer times the factor on the edge
# into it, all taken modulo 1_000_000_007. Unit 0 itself is 1.
class Solution:
    def baseUnitConversions(self, conversions: List[List[int]]) -> List[int]:
        MOD = 10 ** 9 + 7
        n = len(conversions) + 1
        graph = [[] for _ in range(n)]
        for source, target, factor in conversions:
            graph[source].append((target, factor))
        ans = [0] * n
        ans[0] = 1
        stack = [0]
        while stack:
            u = stack.pop()
            for v, f in graph[u]:
                ans[v] = ans[u] * f % MOD
                stack.append(v)
        return ans

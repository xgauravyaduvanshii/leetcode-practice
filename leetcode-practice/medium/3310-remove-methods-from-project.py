# LeetCode 3310. Remove Methods From Project — Medium
# https://leetcode.com/problems/remove-methods-from-project/
# Submission 2207099540 — Accepted, Python3

# My thinking:
# The suspicious methods are k plus everything reachable from it, so I
# walk the invocation graph from k. The group can only be removed when
# no method outside it invokes one inside it; if any invocation crosses
# that boundary, nothing is removed, otherwise the answer is every
# method that is not suspicious.

from typing import List


class Solution:
    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(n)]
        for a, b in invocations:
            graph[a].append(b)
        suspicious = {k}
        stack = [k]
        while stack:
            u = stack.pop()
            for v in graph[u]:
                if v not in suspicious:
                    suspicious.add(v)
                    stack.append(v)
        for a, b in invocations:
            if a not in suspicious and b in suspicious:
                return list(range(n))
        return [i for i in range(n) if i not in suspicious]

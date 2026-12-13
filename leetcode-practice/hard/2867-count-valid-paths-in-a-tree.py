# LeetCode 2867. Count Valid Paths in a Tree — Hard
# https://leetcode.com/problems/count-valid-paths-in-a-tree/
# Submission 2211260257 — Accepted, Python3
#
# My thinking: I sieve the primes up to n, then split
# the non-prime nodes into connected components. A valid
# path holds exactly one prime, so for each prime I count
# the single nodes beside it plus the pairs formed by
# joining two different neighbouring components through
# it.

from typing import List


class Solution:
    def countPaths(self, n: int, edges: List[List[int]]) -> int:
        is_prime = [True] * (n + 1)
        if n >= 0:
            is_prime[0] = False
        if n >= 1:
            is_prime[1] = False
        p = 2
        while p * p <= n:
            if is_prime[p]:
                for q in range(p * p, n + 1, p):
                    is_prime[q] = False
            p += 1
        adj = [[] for _ in range(n + 1)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        comp = [-1] * (n + 1)
        comp_size = []
        for start in range(1, n + 1):
            if is_prime[start] or comp[start] != -1:
                continue
            cid = len(comp_size)
            size = 0
            stack = [start]
            comp[start] = cid
            while stack:
                u = stack.pop()
                size += 1
                for v in adj[u]:
                    if not is_prime[v] and comp[v] == -1:
                        comp[v] = cid
                        stack.append(v)
            comp_size.append(size)
        ans = 0
        for prime_node in range(2, n + 1):
            if not is_prime[prime_node]:
                continue
            seen = set()
            sizes = []
            for v in adj[prime_node]:
                if not is_prime[v]:
                    cid = comp[v]
                    if cid not in seen:
                        seen.add(cid)
                        sizes.append(comp_size[cid])
            s = sum(sizes)
            pairs = (s * s - sum(x * x for x in sizes)) // 2
            ans += s + pairs
        return ans

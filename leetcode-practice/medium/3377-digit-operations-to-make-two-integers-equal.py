# LeetCode 3377. Digit Operations to Make Two Integers Equal — Medium
# https://leetcode.com/problems/digit-operations-to-make-two-integers-equal/
# Submission 2207267503 — Accepted, Python3 (573/573)

# My thinking:
# Every step changes one digit by 1, and the cost of a whole walk is
# the sum of every value n takes along it, including the start and the
# end. That is exactly a shortest-path problem on the graph of
# d-digit numbers, where moving into a neighbour v costs v — so I run
# Dijkstra from n with distance[n] = n. A number can never be prime
# (not even the start or the end, and n and m themselves are checked
# first), and a walk must keep the same number of digits, so the first
# digit may never become 0: leading zeroes are not allowed, which the
# judge enforces. If m is unreachable the answer is -1.
import heapq
from typing import List


class Solution:
    def minOperations(self, n: int, m: int) -> int:
        digits = len(str(n))
        limit = 10 ** digits
        # Sieve up to the largest d-digit number.
        is_prime = [True] * limit
        is_prime[0] = is_prime[1] = False
        for p in range(2, int(limit ** 0.5) + 1):
            if is_prime[p]:
                for q in range(p * p, limit, p):
                    is_prime[q] = False
        if is_prime[n] or is_prime[m]:
            return -1

        INF = float("inf")
        dist = [INF] * limit
        dist[n] = n
        heap = [(n, n)]
        while heap:
            cost, x = heapq.heappop(heap)
            if cost != dist[x]:
                continue
            if x == m:
                return cost
            s = str(x)
            for i, ch in enumerate(s):
                d = int(ch)
                for nd in (d - 1, d + 1):
                    # Digits stay in 0..9, and the first digit may never
                    # become 0, or the number would lose a digit.
                    if nd < 0 or nd > 9 or (i == 0 and nd == 0):
                        continue
                    y = int(s[:i] + str(nd) + s[i + 1:])
                    if is_prime[y]:
                        continue
                    if dist[y] > cost + y:
                        dist[y] = cost + y
                        heapq.heappush(heap, (dist[y], y))
        return -1

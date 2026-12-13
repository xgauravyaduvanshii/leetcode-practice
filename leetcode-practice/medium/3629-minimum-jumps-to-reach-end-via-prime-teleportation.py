# LeetCode 3629. Minimum Jumps to Reach End via Prime Teleportation — Medium
# https://leetcode.com/problems/minimum-jumps-to-reach-end-via-prime-teleportation/
# Submission 2207993688 — Accepted, Python3 (934/934)
#
# My thinking: this is a shortest path on indices, so breadth-first
# search from index 0 gives the minimum jumps. From any index I
# can step to i-1 or i+1, and if nums[i] is itself a prime p I can
# teleport to every index j whose value is divisible by p. To make
# the teleports cheap I sieve smallest prime factors up to 1e6,
# then bucket every index j under each distinct prime factor of
# nums[j]. When I first stand on a prime p I visit every
# unvisited index in bucket p and then clear the bucket, so each
# bucket is used at most once and the whole search stays linear.
# The first time index n-1 is reached, its distance is the answer.
# O(max(nums) log log max(nums) + n log nums[i]) time, O(max(nums)
# + n) extra space.
from collections import deque


class Solution:
    def minJumps(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return 0
        max_val = max(nums)
        # Smallest prime factor for every value up to max(nums).
        spf = list(range(max_val + 1))
        for i in range(2, int(max_val ** 0.5) + 1):
            if spf[i] == i:
                for j in range(i * i, max_val + 1, i):
                    if spf[j] == j:
                        spf[j] = i

        def prime_factors(x: int) -> set:
            factors = set()
            while x > 1:
                p = spf[x]
                factors.add(p)
                while x % p == 0:
                    x //= p
            return factors

        # buckets[p] = indices j with nums[j] divisible by prime p.
        buckets: dict = {}
        for j, v in enumerate(nums):
            for p in prime_factors(v):
                buckets.setdefault(p, []).append(j)
        dist = [-1] * n
        dist[0] = 0
        queue = deque([0])
        while queue:
            i = queue.popleft()
            d = dist[i]
            for nb in (i - 1, i + 1):
                if 0 <= nb < n and dist[nb] == -1:
                    if nb == n - 1:
                        return d + 1
                    dist[nb] = d + 1
                    queue.append(nb)
            # Teleport: nums[i] itself must be prime.
            if nums[i] > 1 and spf[nums[i]] == nums[i]:
                p = nums[i]
                for j in buckets.get(p, []):
                    if dist[j] == -1:
                        if j == n - 1:
                            return d + 1
                        dist[j] = d + 1
                        queue.append(j)
                buckets[p] = []
        return dist[n - 1]

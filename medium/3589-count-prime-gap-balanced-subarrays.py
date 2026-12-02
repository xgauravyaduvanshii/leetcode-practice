# LeetCode 3589. Count Prime-Gap Balanced Subarrays — Medium
# https://leetcode.com/problems/count-prime-gap-balanced-subarrays/
# Submission 2207847402 — Accepted, Python3 (965/965)
#
# My thinking: only the primes inside a subarray matter, so I
# sieve the primes up to max(nums) and list their positions.
# A subarray is fixed by the first and last prime it contains,
# say primes a..b in that list: it is balanced when it holds at
# least two primes and max - min of those primes is at most k.
# I slide a window over the prime list with two monotone deques
# (one tracking the max prime, one the min) so the window always
# holds the widest valid run ending at b. For that b, the right
# end of the subarray can be anywhere from pos[b] up to just
# before the next prime, and the left end can start anywhere from
# just after the prime before a up to pos[a] — and summing those
# left choices over every valid a telescopes to
# pos[b-1] - pos[left-1]. Multiplying the right choices by the
# telescoped left choices counts every valid subarray exactly
# once. O(max(nums) log log max(nums) + n) time, O(n) space.
from collections import deque
from typing import List


class Solution:
    def primeSubarray(self, nums: List[int], k: int) -> int:
        n = len(nums)
        limit = max(nums)
        if limit < 2:
            return 0
        is_prime = [True] * (limit + 1)
        is_prime[0] = is_prime[1] = False
        for p in range(2, int(limit ** 0.5) + 1):
            if is_prime[p]:
                for q in range(p * p, limit + 1, p):
                    is_prime[q] = False
        pos = [i for i, v in enumerate(nums) if v >= 2 and is_prime[v]]
        vals = [nums[i] for i in pos]
        m = len(pos)
        if m < 2:
            return 0
        max_d = deque()  # decreasing prime values, front is the window max
        min_d = deque()  # increasing prime values, front is the window min
        ans = 0
        left = 0  # first prime index of the current valid window
        for b in range(m):
            while max_d and vals[max_d[-1]] <= vals[b]:
                max_d.pop()
            max_d.append(b)
            while min_d and vals[min_d[-1]] >= vals[b]:
                min_d.pop()
            min_d.append(b)
            while vals[max_d[0]] - vals[min_d[0]] > k:
                if max_d[0] == left:
                    max_d.popleft()
                if min_d[0] == left:
                    min_d.popleft()
                left += 1
            if b - left + 1 >= 2:
                right_choices = (pos[b + 1] if b + 1 < m else n) - pos[b]
                # Left choices summed over a in [left, b-1] telescope:
                # sum (pos[a] - pos[a-1]) = pos[b-1] - pos[left-1].
                left_choices = pos[b - 1] - (pos[left - 1] if left > 0 else -1)
                ans += right_choices * left_choices
        return ans

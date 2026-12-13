# LeetCode 4032. Longest Subarray With at Most K Distinct Prime Factors — Medium
# https://leetcode.com/problems/longest-subarray-with-at-most-k-distinct-prime-factors/
# Submission 2209302032 — Accepted, Python3
#
# My thinking: a subarray is valid exactly when the union of the
# distinct prime factors of its elements has at most k members,
# and that property only gets worse as the window grows — so a
# sliding window works. I sieve the smallest prime factor of every
# number up to max(nums) once, which lets me factor any element
# quickly, and keep a count of how many distinct primes are in the
# current window. I expand the right end, and whenever the window
# holds more than k distinct primes I shrink it from the left until
# it is valid again, tracking the longest valid length seen.
class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
        max_v = max(nums)
        spf = list(range(max_v + 1))
        for i in range(2, int(max_v ** 0.5) + 1):
            if spf[i] == i:
                for j in range(i * i, max_v + 1, i):
                    if spf[j] == j:
                        spf[j] = i
        def factors(x):
            res = []
            while x > 1:
                p = spf[x]
                res.append(p)
                while x % p == 0:
                    x //= p
            return res
        cnt = {}
        distinct = 0
        ans = 0
        left = 0
        for right, v in enumerate(nums):
            for p in factors(v):
                if cnt.get(p, 0) == 0:
                    distinct += 1
                cnt[p] = cnt.get(p, 0) + 1
            while distinct > k:
                for p in factors(nums[left]):
                    cnt[p] -= 1
                    if cnt[p] == 0:
                        distinct -= 1
                left += 1
            ans = max(ans, right - left + 1)
        return ans

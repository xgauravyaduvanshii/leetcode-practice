# LeetCode 2818. Apply Operations to Maximize Score — Hard
# https://leetcode.com/problems/apply-operations-to-maximize-score/
# Submission 2211245713 — Accepted, Python3
#
# My thinking: a number's prime score is its count of
# distinct prime factors. Monotonic stacks tell me, for
# each position, how many subarrays pick it as their
# maximum, so I take the largest values first and
# multiply the score by each value raised to the number
# of operations it can serve.

from typing import List


class Solution:
    def maximumScore(self, nums: List[int], k: int) -> int:
        MOD = 10 ** 9 + 7
        n = len(nums)
        def prime_score(x):
            s = set()
            d = 2
            while d * d <= x:
                if x % d == 0:
                    s.add(d)
                    while x % d == 0:
                        x //= d
                d += 1 if d == 2 else 2
            if x > 1:
                s.add(x)
            return len(s)
        score = [prime_score(x) for x in nums]
        left = [-1] * n
        right = [n] * n
        stack = []
        for i in range(n):
            while stack and score[stack[-1]] < score[i]:
                stack.pop()
            if stack:
                left[i] = stack[-1]
            stack.append(i)
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and score[stack[-1]] <= score[i]:
                stack.pop()
            if stack:
                right[i] = stack[-1]
            stack.append(i)
        order = sorted(range(n), key=lambda i: -nums[i])
        ans = 1
        for i in order:
            if k == 0:
                break
            cnt = (i - left[i]) * (right[i] - i)
            take = min(cnt, k)
            ans = ans * pow(nums[i], take, MOD) % MOD
            k -= take
        return ans

# LeetCode 2801. Count Stepping Numbers in Range — Hard
# https://leetcode.com/problems/count-stepping-numbers-in-range/
# Submission 2211241187 — Accepted, Python3
#
# My thinking: I count the stepping numbers up to a
# bound with digit DP, walking the digits while tracking
# tightness, whether any digit is placed yet, and the
# last digit, keeping only steps of size one. The answer
# is count(high) minus count(low), plus one when low
# itself steps.

class Solution:
    def countSteppingNumbers(self, low: str, high: str) -> int:
        MOD = 10 ** 9 + 7
        from functools import lru_cache
        def count_le(s):
            @lru_cache(maxsize=None)
            def f(i, tight, started, last):
                if i == len(s):
                    return 1 if started else 0
                limit = int(s[i]) if tight else 9
                total = 0
                for d in range(limit + 1):
                    ntight = tight and d == limit
                    if not started and d == 0:
                        total = (total + f(i + 1, ntight, False, -1)) % MOD
                    elif not started:
                        total = (total + f(i + 1, ntight, True, d)) % MOD
                    elif abs(d - last) == 1:
                        total = (total + f(i + 1, ntight, True, d)) % MOD
                return total
            return f(0, True, False, -1)
        def is_stepping(s):
            return all(abs(int(s[i]) - int(s[i + 1])) == 1 for i in range(len(s) - 1))
        return (count_le(high) - count_le(low) + (1 if is_stepping(low) else 0)) % MOD

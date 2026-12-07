# LeetCode 2827. Number of Beautiful Integers in the Range — Hard
# https://leetcode.com/problems/number-of-beautiful-integers-in-the-range/
# Submission 2211248169 — Accepted, Python3
#
# My thinking: I count the numbers up to a bound with
# digit DP, tracking tightness, whether any digit is
# placed yet, the remainder modulo k, and the even-
# minus-odd digit balance. A number counts when it is
# started, divisible by k, and balanced. The answer is
# count(high) minus count(low - 1).

class Solution:
    def numberOfBeautifulIntegers(self, low: int, high: int, k: int) -> int:
        from functools import lru_cache
        def count_le(s):
            n = len(s)
            @lru_cache(maxsize=None)
            def f(i, tight, started, mod, diff):
                if i == n:
                    return 1 if started and mod == 0 and diff == 0 else 0
                limit = int(s[i]) if tight else 9
                total = 0
                for d in range(limit + 1):
                    ntight = tight and d == limit
                    if not started and d == 0:
                        total += f(i + 1, ntight, False, 0, 0)
                    else:
                        nmod = (mod * 10 + d) % k
                        ndiff = diff + (1 if d % 2 == 0 else -1)
                        total += f(i + 1, ntight, True, nmod, ndiff)
                return total
            return f(0, True, False, 0, 0)
        return count_le(str(high)) - count_le(str(low - 1))

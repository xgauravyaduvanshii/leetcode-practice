# LeetCode 3932. Count K-th Roots in a Range — Medium
# https://leetcode.com/problems/count-k-th-roots-in-a-range/
# Submission 2208908233 — Accepted, Python3 (1002/1002 testcases)
#
# My thinking: the perfect k-th powers up to n are exactly 0^k,
# 1^k, 2^k, ... up to the largest x with x^k <= n, so there are
# that largest x plus one of them (counting 0). I find that largest
# x by binary search, multiplying with an early stop as soon as the
# running product passes n so no overflow or huge powers are ever
# built. The answer for [l, r] is then count(r) minus count(l - 1).
# When k is 1 every integer is a first power, so count(n) is just
# n + 1 and no search is needed. The search takes O(k log n) steps.
class Solution:
    def countKthRoots(self, l: int, r: int, k: int) -> int:
        def count(n: int) -> int:
            # Number of x >= 0 with x**k <= n.
            if n < 0:
                return 0
            if k == 1:
                return n + 1
            lo, hi = 0, 10**6
            while lo < hi:
                mid = (lo + hi + 1) // 2
                power = 1
                fits = True
                for _ in range(k):
                    power *= mid
                    if power > n:
                        fits = False
                        break
                if fits:
                    lo = mid
                else:
                    hi = mid - 1
            return lo + 1

        return count(r) - count(l - 1)

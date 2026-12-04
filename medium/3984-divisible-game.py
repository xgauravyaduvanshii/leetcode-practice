# LeetCode 3984. Divisible Game — Medium
# https://leetcode.com/problems/divisible-game/
# Submission 2209145407 — Accepted, Python3
#
# My thinking: for a fixed divisor k, Alice's and Bob's scores only
# depend on the subsequence of numbers divisible by k, and the
# difference (Alice minus Bob) for that subsequence is a classic
# maximum-subarray problem on the transformed values: I track the
# running prefix sums and the smallest "base" seen so far, which
# gives the best difference for this k in one pass. Every number
# contributes its own divisors, so I enumerate divisors of each
# number by trial division up to its square root and group the
# positions by divisor. A divisor that divides nothing still gives
# a difference of minus the smallest number in the array. I take
# the best difference over all candidate divisors and multiply by
# that divisor, modulo 1e9 + 7.
class Solution:
    def divisibleGame(self, nums: list[int]) -> int:
        import math
        MOD = 10 ** 9 + 7
        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x
        divs = {}
        for i, x in enumerate(nums):
            if x < 2:
                continue
            r = math.isqrt(x)
            for d in range(2, r + 1):
                if x % d == 0:
                    divs.setdefault(d, []).append((i, x))
                    q = x // d
                    if q != d and q > 1:
                        divs.setdefault(q, []).append((i, x))
            divs.setdefault(x, []).append((i, x))
        candidates = sorted(set(divs) | {2})
        best_diff = None
        best_k = None
        min_num = min(nums)
        for k in candidates:
            pos = divs.get(k)
            if not pos:
                diff = -min_num
            else:
                best = None
                min_val = None
                dsum = 0
                for p, v in pos:
                    cur = 2 * (dsum + v) - pref[p + 1]
                    base = 2 * dsum - pref[p]
                    if min_val is None or base < min_val:
                        min_val = base
                    cand = cur - min_val
                    if best is None or cand > best:
                        best = cand
                    dsum += v
                diff = best
            if best_diff is None or diff > best_diff:
                best_diff = diff
                best_k = k
        return (best_diff * best_k) % MOD

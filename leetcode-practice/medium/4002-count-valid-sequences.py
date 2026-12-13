# LeetCode 4002. Count Valid Sequences — Medium
# https://leetcode.com/problems/count-valid-sequences/
# Submission 2209244598 — Accepted, Python3
#
# My thinking: a sequence of k positive integers summing to n is a
# composition, counted by C(n-1, k-1). Its product is odd only when
# every entry is odd, so I subtract the all-odd compositions from
# the total. Writing each entry as 2*x_i + 1, the odd entries sum
# to n - k over k parts, which is possible only when n - k is even;
# then the count is C((n+k)/2 - 1, k-1). Factorials and inverse
# factorials modulo 1e9+7 make each combination O(1).
class Solution:
    def countValidSequences(self, n: int, k: int) -> int:
        MOD = 10 ** 9 + 7
        fact = [1] * (n + 1)
        for i in range(1, n + 1):
            fact[i] = fact[i - 1] * i % MOD
        inv_fact = [1] * (n + 1)
        inv_fact[n] = pow(fact[n], MOD - 2, MOD)
        for i in range(n, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % MOD

        def comb(a: int, b: int) -> int:
            if b < 0 or b > a:
                return 0
            return fact[a] * inv_fact[b] % MOD * inv_fact[a - b] % MOD

        total = comb(n - 1, k - 1)
        if (n - k) % 2 == 1:
            return total
        odd = comb((n + k) // 2 - 1, k - 1)
        return (total - odd) % MOD

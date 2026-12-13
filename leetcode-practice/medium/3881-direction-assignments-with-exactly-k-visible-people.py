# LeetCode 3881. Direction Assignments with Exactly K Visible People — Medium
# https://leetcode.com/problems/direction-assignments-with-exactly-k-visible-people/
# Submission 2208861160 — Accepted, Python3 (999/999)
#
# My thinking: only the people other than pos matter for the
# count, and each of them is forced one way or the other. A
# person left of pos is visible exactly when they face left,
# and a person right of pos is visible exactly when they face
# right; anyone not visible must face the other way. So with
# L people on the left and R on the right, I choose i of the
# left ones to be visible and k - i of the right ones, which
# can be done in C(L, i) * C(R, k - i) ways, and I add that
# over every feasible i. The person at pos faces either way
# freely, which doubles the total. The binomial coefficients
# come from factorials and inverse factorials modulo 10**9+7.
# O(n) time and space.
MOD = 10 ** 9 + 7


class Solution:
    def countVisiblePeople(self, n: int, pos: int, k: int) -> int:
        left = pos
        right = n - 1 - pos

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

        ways = 0
        for i in range(max(0, k - right), min(left, k) + 1):
            ways = (ways + comb(left, i) * comb(right, k - i)) % MOD
        return ways * 2 % MOD

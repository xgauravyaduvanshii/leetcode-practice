// LeetCode 4002. Count Valid Sequences — Medium
// https://leetcode.com/problems/count-valid-sequences/
// Submission 2209245941 — Accepted, Java
//
// My thinking: same idea as the Python version — a sequence of k
// positive integers summing to n is a composition, counted by
// C(n-1, k-1). Its product is odd only when every entry is odd, so
// I subtract the all-odd compositions from the total. Writing each
// entry as 2*x_i + 1, the odd entries sum to n - k over k parts,
// which is possible only when n - k is even; then the count is
// C((n+k)/2 - 1, k-1). Factorials and inverse factorials modulo
// 1e9+7 make each combination O(1).
class Solution {
    public int countValidSequences(int n, int k) {
        final int MOD = 1000000007;
        long[] fact = new long[n + 1];
        long[] invFact = new long[n + 1];
        fact[0] = 1;
        for (int i = 1; i <= n; i++) {
            fact[i] = fact[i - 1] * i % MOD;
        }
        invFact[n] = modPow(fact[n], MOD - 2, MOD);
        for (int i = n; i > 0; i--) {
            invFact[i - 1] = invFact[i] * i % MOD;
        }
        long total = comb(n - 1, k - 1, fact, invFact, MOD);
        if ((n - k) % 2 == 1) {
            return (int) total;
        }
        long odd = comb((n + k) / 2 - 1, k - 1, fact, invFact, MOD);
        return (int) ((total - odd + MOD) % MOD);
    }

    private long comb(int a, int b, long[] fact, long[] invFact, int MOD) {
        if (b < 0 || b > a) {
            return 0;
        }
        return fact[a] * invFact[b] % MOD * invFact[a - b] % MOD;
    }

    private long modPow(long base, long exp, int MOD) {
        long result = 1;
        while (exp > 0) {
            if ((exp & 1) == 1) {
                result = result * base % MOD;
            }
            base = base * base % MOD;
            exp >>= 1;
        }
        return result;
    }
}

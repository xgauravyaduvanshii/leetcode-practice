// LeetCode 4126. Count Valid K-Distance Strings — Medium
// https://leetcode.com/problems/count-valid-k-distance-strings/
// Submission 2209530454 — Accepted, C#
//
// My thinking: same idea as the Python version — the first k
// characters are free, and each later character only has to differ
// from the character k places before it, so it has 25 choices. The
// count is 26^k * 25^(n-k) modulo 1,000,000,007.
public class Solution {
    public int CountValidStrings(int n, int k) {
        const long MOD = 1000000007;
        return (int)(ModPow(26, k, MOD) * ModPow(25, n - k, MOD) % MOD);
    }
    private long ModPow(long b, long e, long mod) {
        long r = 1;
        b %= mod;
        while (e > 0) {
            if ((e & 1) == 1) r = r * b % mod;
            b = b * b % mod;
            e >>= 1;
        }
        return r;
    }
}

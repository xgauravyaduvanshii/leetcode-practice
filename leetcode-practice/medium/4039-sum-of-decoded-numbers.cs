// LeetCode 4039. Sum of Decoded Numbers — Medium
// https://leetcode.com/problems/sum-of-decoded-numbers/
// Submission 2209313950 — Accepted, C#
//
// My thinking: the last digit of each encoded number is the width,
// and the remaining digits form d. Splitting the decimal string of
// d after the first `width` digits gives x and y, and the decoded
// value is x raised to the power y. I compute each power modulo
// 1e9 + 7 with binary exponentiation and add them up.
public class Solution {
    public int SumDecoded(long[] nums) {
        const long MOD = 1000000007L;
        long total = 0;
        foreach (long v in nums) {
            long width = v % 10;
            long d = v / 10;
            string s = d.ToString();
            long x = long.Parse(s.Substring(0, (int)width));
            long y = long.Parse(s.Substring((int)width));
            total = (total + ModPow(x, y, MOD)) % MOD;
        }
        return (int)total;
    }

    private long ModPow(long b, long e, long mod) {
        long res = 1 % mod;
        b %= mod;
        while (e > 0) {
            if ((e & 1) == 1) {
                res = res * b % mod;
            }
            b = b * b % mod;
            e >>= 1;
        }
        return res;
    }
}

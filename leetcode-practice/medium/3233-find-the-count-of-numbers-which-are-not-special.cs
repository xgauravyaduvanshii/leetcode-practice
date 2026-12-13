// LeetCode 3233. Find the Count of Numbers Which Are Not Special — Medium
// https://leetcode.com/problems/find-the-count-of-numbers-which-are-not-special/
// Submission 2206827827 — Accepted, C#
//
// My thinking: same idea as the Python version — special numbers
// are exactly the squares of primes, so sieve the primes up to
// sqrt(r), count the prime squares inside [l, r], and subtract
// from the interval length.

public class Solution {
    public int NonSpecialCount(int l, int r) {
        int limit = (int)Math.Sqrt(r) + 1;
        bool[] isPrime = new bool[limit + 1];
        for (int i = 2; i <= limit; i++) isPrime[i] = true;
        for (int i = 2; i * i <= limit; i++) {
            if (isPrime[i]) {
                for (int j = i * i; j <= limit; j += i) {
                    isPrime[j] = false;
                }
            }
        }
        int special = 0;
        for (int p = 2; p <= limit; p++) {
            if (isPrime[p]) {
                long sq = (long)p * p;
                if (sq >= l && sq <= r) special++;
            }
        }
        return (r - l + 1) - special;
    }
}

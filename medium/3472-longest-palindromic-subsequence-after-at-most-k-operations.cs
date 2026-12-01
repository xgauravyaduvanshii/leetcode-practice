// LeetCode 3472. Longest Palindromic Subsequence After at Most K Operations — Medium
// https://leetcode.com/problems/longest-palindromic-subsequence-after-at-most-k-operations/
// Submission 2207450639 — Accepted, C#
//
// My thinking: changing a character costs the circular alphabet
// distance: two letters a apart on the 26-cycle can be made equal for
// min(a, 26-a) operations, by moving both towards a meeting letter. A
// palindrome is built from the outside in, so instead of tracking the
// operation budget directly I track, for every interval, the cheapest
// cost of each possible palindrome length inside it: cost[l][r][m] is
// the minimum operations needed for a palindromic subsequence of
// length m in s[l..r]. Skipping an end never hurts, so the cost is the
// min of the two one-shorter intervals; or I use both ends as a pair,
// paying their circular distance plus the cheapest palindrome of
// length m-2 inside. A single character costs 0, and an empty interval
// costs 0 for length 0. I only need the last two interval lengths at
// a time, so I roll the layers. The answer is the largest m whose
// cheapest cost over the whole string is within k.

public class Solution {
    public int LongestPalindromicSubsequence(string s, int k) {
        int n = s.Length;
        const int INF = 1000000000;
        // Length-0 intervals: only length 0 is possible, for free.
        int[][] prev2 = new int[n + 1][];
        for (int i = 0; i <= n; i++) prev2[i] = new int[] { 0 };
        // Length-1 intervals: length 0 or 1, both free.
        int[][] prev1 = new int[n][];
        for (int i = 0; i < n; i++) prev1[i] = new int[] { 0, 0 };
        for (int len = 2; len <= n; len++) {
            int[][] cur = new int[n - len + 1][];
            for (int l = 0; l <= n - len; l++) {
                int r = l + len - 1;
                int diff = Math.Abs(s[l] - s[r]);
                int d = diff <= 13 ? diff : 26 - diff;
                int[] A = prev1[l + 1]; // cost inside s[l+1..r]
                int[] B = prev1[l];     // cost inside s[l..r-1]
                int[] C = prev2[l + 1]; // cost inside s[l+1..r-1]
                int[] nw = new int[len + 1];
                nw[0] = 0;
                nw[1] = 0;
                for (int m = 2; m <= len; m++) {
                    int best = INF;
                    if (m < A.Length) best = Math.Min(best, A[m]);
                    if (m < B.Length) best = Math.Min(best, B[m]);
                    // Pair the ends: C[m-2] inside plus d for the pair.
                    if (m - 2 < C.Length) best = Math.Min(best, C[m - 2] + d);
                    nw[m] = best;
                }
                cur[l] = nw;
            }
            prev2 = prev1;
            prev1 = cur;
        }
        int[] finalCost = prev1[0];
        int ans = 0;
        for (int m = 0; m < finalCost.Length; m++) {
            if (finalCost[m] <= k) ans = m;
        }
        return ans;
    }
}

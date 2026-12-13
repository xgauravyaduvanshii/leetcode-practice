// LeetCode 3332. Maximum Points Tourist Can Earn — Medium
// https://leetcode.com/problems/maximum-points-tourist-can-earn/
// Submission 2207118069 — Accepted, C#
//
// My thinking: same idea as the Python version — the best score of a
// trip only depends on the city it ends in, so I keep one best value
// per city. On day zero I may start anywhere and stay, or start
// somewhere and move in; each later day I either stay where I am or
// arrive from any city, taking the best of both.

public class Solution {
    public int MaxScore(int n, int k, int[][] stayScore, int[][] travelScore) {
        int[] dp = new int[n];
        for (int c = 0; c < n; c++) {
            int best = stayScore[0][c];
            for (int prev = 0; prev < n; prev++) {
                if (travelScore[prev][c] > best) best = travelScore[prev][c];
            }
            dp[c] = best;
        }
        for (int day = 1; day < k; day++) {
            int[] next = new int[n];
            for (int c = 0; c < n; c++) {
                int best = dp[c] + stayScore[day][c];
                for (int prev = 0; prev < n; prev++) {
                    int cand = dp[prev] + travelScore[prev][c];
                    if (cand > best) best = cand;
                }
                next[c] = best;
            }
            dp = next;
        }
        int ans = dp[0];
        for (int c = 1; c < n; c++) {
            if (dp[c] > ans) ans = dp[c];
        }
        return ans;
    }
}

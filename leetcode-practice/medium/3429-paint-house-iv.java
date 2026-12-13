// LeetCode 3429. Paint House IV — Medium
// https://leetcode.com/problems/paint-house-iv/
// Submission 2207355712 — Accepted, Java
//
// My thinking: same idea as the Python version — walk the mirror
// pairs from the outside in, keeping the cheapest cost for every
// colour pair of the current pair. Each new pair's colours must differ
// from the previous pair's colours on the same side (neighbours), so
// each state takes the minimum over the compatible old states. Longs
// are used because the total cost can exceed 32 bits.
class Solution {
    public long minCost(int n, int[][] cost) {
        long INF = Long.MAX_VALUE / 4;
        // dp[a][b]: cheapest cost so far with the outermost pair
        // painted a (left house) and b (right house).
        long[][] dp = new long[3][3];
        for (int a = 0; a < 3; a++) {
            for (int b = 0; b < 3; b++) {
                dp[a][b] = (a != b) ? cost[0][a] + cost[n - 1][b] : INF;
            }
        }
        for (int i = 1; i < n / 2; i++) {
            int j = n - 1 - i;
            long[][] ndp = new long[3][3];
            for (int a = 0; a < 3; a++) {
                for (int b = 0; b < 3; b++) {
                    ndp[a][b] = INF;
                    if (a == b) continue;
                    long best = INF;
                    for (int c = 0; c < 3; c++) {
                        if (c == a) continue;
                        for (int d = 0; d < 3; d++) {
                            if (d == b || c == d) continue;
                            best = Math.min(best, dp[c][d]);
                        }
                    }
                    ndp[a][b] = cost[i][a] + cost[j][b] + best;
                }
            }
            dp = ndp;
        }
        long ans = INF;
        for (int a = 0; a < 3; a++) {
            for (int b = 0; b < 3; b++) {
                if (a != b) ans = Math.min(ans, dp[a][b]);
            }
        }
        return ans;
    }
}

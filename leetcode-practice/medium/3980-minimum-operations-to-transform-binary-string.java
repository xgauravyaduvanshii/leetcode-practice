// LeetCode 3980. Minimum Operations to Transform Binary String — Medium
// https://leetcode.com/problems/minimum-operations-to-transform-binary-string/
// Submission 2209137451 — Accepted, Java
//
// My thinking: I scan the strings left to right with a tiny dynamic
// program whose only state is whether a carry is coming into this
// position from the previous one. At each position I try flipping
// the current bit (only allowed when it is 0, since flipping a 1
// would break it) and optionally a "pair" operation that borrows
// from the next bit — that costs 1 extra when the next bit is 1
// (it becomes the carry) and 2 when it is 0 (it has to be fixed
// first). After those operations the bit either already equals the
// target, or it is 0 and I pay one more operation to flip it to 1.
// A bit that is 1 while the target is 0 can never be fixed, so that
// branch dies. The answer is the cheapest cost ending with no carry.
class Solution {
    public int minOperations(String s1, String s2) {
        int n = s1.length();
        int[] a = new int[n];
        int[] b = new int[n];
        for (int i = 0; i < n; i++) {
            a[i] = s1.charAt(i) - '0';
            b[i] = s2.charAt(i) - '0';
        }
        final int INF = (int) 1e9;
        int[] dp = {0, INF};
        for (int i = 0; i < n; i++) {
            int[] ndp = {INF, INF};
            for (int c = 0; c < 2; c++) {
                int cur = dp[c];
                if (cur == INF) continue;
                int bit = a[i] ^ c;
                for (int op1 = 0; op1 < 2; op1++) {
                    if (op1 == 1 && bit == 1) continue;
                    int b1 = bit ^ op1;
                    for (int p = 0; p < 2; p++) {
                        int cost;
                        int carryNext;
                        if (p == 1) {
                            if (i + 1 >= n || b1 == 0) continue;
                            if (a[i + 1] == 1) {
                                cost = op1 + 1;
                                carryNext = 1;
                            } else {
                                cost = op1 + 2;
                                carryNext = 0;
                            }
                        } else {
                            cost = op1;
                            carryNext = 0;
                        }
                        int b2 = b1 ^ p;
                        if (b2 == b[i]) {
                        } else if (b2 == 0) {
                            cost += 1;
                        } else {
                            continue;
                        }
                        ndp[carryNext] = Math.min(ndp[carryNext], cur + cost);
                    }
                }
            }
            dp = ndp;
        }
        return dp[0] >= INF ? -1 : dp[0];
    }
}

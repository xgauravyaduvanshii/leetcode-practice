// LeetCode 4104. Count Valid Substrings II — Medium
// https://leetcode.com/problems/count-valid-substrings-ii/
// Submission 2209492389 — Accepted, C#
//
// My thinking: same idea as the Python version — a substring is
// valid when it does not contain "abc" as a subsequence. For each
// right end r I keep p, the start of the latest a...b...c triple
// ending at or before r: lastA tracks the latest 'a', bestAB is that
// 'a' once a 'b' follows it, and a 'c' promotes bestAB to p. A
// substring ending at r contains such a triple exactly when its
// start is at or before p, so the valid ones ending at r number
// r - p.
public class Solution {
    public long CountValidSubstrings(string s) {
        long ans = 0;
        int lastA = -1;
        int bestAB = -1;
        int p = -1;
        for (int r = 0; r < s.Length; r++) {
            char ch = s[r];
            if (ch == 'a') {
                lastA = r;
            } else if (ch == 'b') {
                if (lastA != -1) {
                    bestAB = lastA;
                }
            } else if (ch == 'c') {
                if (bestAB != -1) {
                    p = bestAB;
                }
            }
            ans += r - p;
        }
        return ans;
    }
}

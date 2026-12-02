// LeetCode 3639. Minimum Time to Activate String — Medium
// https://leetcode.com/problems/minimum-time-to-activate-string/
// Submission 2208009795 — Accepted, Java (970/970)
//
// My thinking: same idea as the Python version — at time t the
// first t+1 positions of order are starred, and a substring is
// valid exactly when it touches a starred position. So the valid
// count is all substrings minus the substrings hidden inside
// maximal runs of unstarred positions, where a run of length L
// hides L(L+1)/2 substrings. The count only grows with t, so I
// binary-search the smallest t reaching k, and answer -1 when
// even t = n-1 (every substring valid) falls short. Counts use
// long because n(n+1)/2 can exceed an int.
class Solution {
    public int minTime(String s, int[] order, int k) {
        int n = s.length();
        long total = (long) n * (n + 1) / 2;
        if (total < k) return -1;
        if (validCount(order, n, total, n - 1) < k) return -1;
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (validCount(order, n, total, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private long validCount(int[] order, int n, long total, int t) {
        boolean[] starred = new boolean[n];
        for (int i = 0; i <= t; i++) starred[order[i]] = true;
        long hidden = 0, run = 0;
        for (int i = 0; i < n; i++) {
            if (starred[i]) {
                hidden += run * (run + 1) / 2;
                run = 0;
            } else {
                run++;
            }
        }
        hidden += run * (run + 1) / 2;
        return total - hidden;
    }
}

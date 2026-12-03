// LeetCode 3771. Total Score of Dungeon Runs — Medium
// https://leetcode.com/problems/total-score-of-dungeon-runs/
// Submission 2208435297 — Accepted, Java (977/977)
//
// My thinking: for a run starting at room j, the health on entering
// room i is hp minus the damage taken so far, so room i scores a
// point exactly when the prefix damage before i is at most
// hp - requirement[i]. For a fixed end room j, the starts that fail
// are the ones whose prefix damage is already too large — I count
// those with a binary search over the prefix sums (which are
// non-decreasing, since damage is positive). Total pairs minus the
// failing pairs is the answer.
class Solution {
    public long totalScore(int hp, int[] damage, int[] requirement) {
        int n = damage.length;
        long[] pref = new long[n + 1];
        for (int i = 0; i < n; i++) {
            pref[i + 1] = pref[i] + damage[i];
        }
        long total = (long) n * (n + 1) / 2;
        long bad = 0;
        for (int j = 0; j < n; j++) {
            long threshold = (long) requirement[j] - hp + pref[j + 1];
            int lo = 0;
            int hi = j + 1;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (pref[mid] < threshold) {
                    lo = mid + 1;
                } else {
                    hi = mid;
                }
            }
            bad += lo;
        }
        return total - bad;
    }
}

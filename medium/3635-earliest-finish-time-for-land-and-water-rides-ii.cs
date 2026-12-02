// LeetCode 3635. Earliest Finish Time for Land and Water Rides II — Medium
// https://leetcode.com/problems/earliest-finish-time-for-land-and-water-rides-ii/
// Submission 2208001881 — Accepted, C# (628/628)
//
// My thinking: same idea as the Python version — there are only
// two orders to try (land first then water, or water first then
// land), and in each order the first ride can be any ride of its
// kind, started at its opening time. For a fixed order, sort the
// second rides by start time and precompute two helpers: the
// prefix minimum duration (the quickest second ride among those
// already open) and the suffix minimum of (start + duration) (the
// earliest any later-opening second ride can finish on its own).
// For a first ride finishing at f1, binary-search the split:
// second rides open by f1 can start at f1 and finish at f1 +
// the prefix minimum duration, while later rides finish at the
// suffix minimum. Take the best over all first rides and both
// orders. O((n + m) log (n + m)) time, O(n + m) extra space.
public class Solution {
    public int EarliestFinishTime(int[] landStartTime, int[] landDuration, int[] waterStartTime, int[] waterDuration) {
        return Math.Min(
            BestOrder(landStartTime, landDuration, waterStartTime, waterDuration),
            BestOrder(waterStartTime, waterDuration, landStartTime, landDuration));
    }

    private int BestOrder(int[] firstStart, int[] firstDur, int[] secondStart, int[] secondDur) {
        int m = secondStart.Length;
        var pairs = new List<(int start, int dur)>(m);
        for (int i = 0; i < m; i++) pairs.Add((secondStart[i], secondDur[i]));
        pairs.Sort((a, b) => a.start.CompareTo(b.start));
        int[] starts = new int[m];
        int[] durs = new int[m];
        for (int i = 0; i < m; i++) { starts[i] = pairs[i].start; durs[i] = pairs[i].dur; }
        // pref[i] = shortest duration among second rides 0..i.
        int[] pref = new int[m];
        for (int i = 0; i < m; i++) pref[i] = i == 0 ? durs[i] : Math.Min(pref[i - 1], durs[i]);
        // suff[i] = earliest finish among second rides i..m-1 on their own.
        int[] suff = new int[m];
        for (int i = m - 1; i >= 0; i--) {
            int v = starts[i] + durs[i];
            suff[i] = i == m - 1 ? v : Math.Min(suff[i + 1], v);
        }
        int ans = int.MaxValue;
        for (int k = 0; k < firstStart.Length; k++) {
            int f1 = firstStart[k] + firstDur[k];
            // Second rides already open at f1: start at f1.
            int idx = UpperBound(starts, f1) - 1;
            if (idx >= 0) ans = Math.Min(ans, f1 + pref[idx]);
            // Second rides opening after f1: finish on their own.
            int idx2 = UpperBound(starts, f1);
            if (idx2 < m) ans = Math.Min(ans, suff[idx2]);
        }
        return ans;
    }

    // First index with value > target (bisect_right).
    private int UpperBound(int[] arr, int target) {
        int lo = 0, hi = arr.Length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (arr[mid] <= target) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}

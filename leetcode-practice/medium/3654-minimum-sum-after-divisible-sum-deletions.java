// LeetCode 3654. Minimum Sum After Divisible Sum Deletions — Medium
// https://leetcode.com/problems/minimum-sum-after-divisible-sum-deletions/
// Submission 2208042262 — Accepted, Java (844/844)
//
// My thinking: same idea as the Python version — deletions
// happen on the original array, and after a deletion the
// remaining elements close the gap, so a deletion always
// removes a contiguous block of the original array. A subarray
// has a sum divisible by k exactly when its two bounding
// prefix sums share the same remainder mod k. Let dp[i] be the
// minimum remaining sum after the first i elements. Either
// element i-1 survives (dp[i-1] + nums[i-1]) or some subarray
// j..i-1 with a divisible sum is deleted, leaving dp[j] — and
// the best such j is the smallest dp[j] seen so far whose
// prefix remainder matches pref[i] mod k. I keep that best
// value per remainder in a map, updating it only after dp[i]
// is computed (so the empty subarray is never used). Values
// are long because n * nums[i] can reach 10^11. O(n) time,
// O(k) extra space.
import java.util.HashMap;
import java.util.Map;

class Solution {
    public long minArraySum(int[] nums, int k) {
        Map<Integer, Long> best = new HashMap<>();
        best.put(0, 0L);
        long pref = 0;
        long dpPrev = 0;
        for (int x : nums) {
            pref += x;
            int r = (int) (pref % k);
            long dp = dpPrev + x;
            Long candidate = best.get(r);
            if (candidate != null) {
                dp = Math.min(dp, candidate);
            }
            best.put(r, Math.min(best.getOrDefault(r, Long.MAX_VALUE), dp));
            dpPrev = dp;
        }
        return dpPrev;
    }
}

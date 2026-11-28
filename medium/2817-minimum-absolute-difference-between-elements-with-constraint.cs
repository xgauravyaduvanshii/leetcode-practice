// LeetCode 2817. Minimum Absolute Difference Between Elements With Constraint — Medium
// https://leetcode.com/problems/minimum-absolute-difference-between-elements-with-constraint/
// Submission 2205322439 — Accepted, C#
//
// My thinking: same idea as the Python version — sweep i
// from left to right, adding nums[i-x] to a sorted set of
// eligible values as it becomes far enough away; the
// predecessor and successor of nums[i] in that set give the
// best pair for this i. A value already in the set means a
// difference of 0.
public class Solution {
    public int MinAbsoluteDifference(IList<int> nums, int x) {
        var seen = new SortedSet<int>();
        int ans = int.MaxValue;
        for (int i = 0; i < nums.Count; i++) {
            if (i >= x) seen.Add(nums[i - x]);
            if (seen.Count == 0) continue;
            int v = nums[i];
            if (seen.Contains(v)) return 0;
            var lower = seen.GetViewBetween(int.MinValue, v - 1);
            if (lower.Count > 0) ans = Math.Min(ans, v - lower.Max);
            var upper = seen.GetViewBetween(v + 1, int.MaxValue);
            if (upper.Count > 0) ans = Math.Min(ans, upper.Min - v);
            if (ans == 0) return 0;
        }
        return ans;
    }
}

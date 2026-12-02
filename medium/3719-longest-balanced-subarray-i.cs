// LeetCode 3719. Longest Balanced Subarray I — Medium
// https://leetcode.com/problems/longest-balanced-subarray-i/
// Submission 2208195752 — Accepted, C# (1001/1001)
//
// My thinking: same idea as the Python version — a
// subarray is balanced when the number of distinct even
// values in it equals the number of distinct odd values.
// For each fixed left end I expand the right end one step
// at a time, keeping the set of distinct even values and
// the set of distinct odd values seen so far in the
// window. Whenever the two sets have the same size the
// window is balanced, so I update the longest length.
// With n <= 1500 the O(n^2) scan is fast enough, using
// O(n) extra space for the two sets.
public class Solution {
    public int LongestBalanced(int[] nums) {
        int n = nums.Length;
        int best = 0;
        for (int left = 0; left < n; left++) {
            var evens = new HashSet<int>();
            var odds = new HashSet<int>();
            for (int right = left; right < n; right++) {
                if (nums[right] % 2 == 0) {
                    evens.Add(nums[right]);
                } else {
                    odds.Add(nums[right]);
                }
                int length = right - left + 1;
                if (evens.Count == odds.Count && length > best) {
                    best = length;
                }
            }
        }
        return best;
    }
}

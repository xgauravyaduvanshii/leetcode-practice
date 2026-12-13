// LeetCode 2958. Length of Longest Subarray With at Most K Frequency — Medium
// https://leetcode.com/problems/length-of-longest-subarray-with-at-most-k-frequency/
// Submission 2206134581 — Accepted, C#
//
// My thinking: same idea as the Python version — a sliding window
// with a frequency table. Extend the right end, shrink from the
// left while the new value appears more than k times, and keep the
// longest valid window seen.
public class Solution {
    public int MaxSubarrayLength(int[] nums, int k) {
        var freq = new Dictionary<int, int>();
        int left = 0, best = 0;
        for (int right = 0; right < nums.Length; right++) {
            int x = nums[right];
            freq.TryGetValue(x, out int c);
            freq[x] = c + 1;
            while (freq[x] > k) {
                freq[nums[left]]--;
                left++;
            }
            best = Math.Max(best, right - left + 1);
        }
        return best;
    }
}

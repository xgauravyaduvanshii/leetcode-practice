// LeetCode 2789. Largest Element in an Array after Merge Operations — Medium
// https://leetcode.com/problems/largest-element-in-an-array-after-merge-operations/
// Submission 2205293309 — Accepted, C#
//
// My thinking: same idea as the Python version — sweep from
// the right, merging each element into the running sum when
// it fits, otherwise starting a new group; the largest
// running sum is the answer.
public class Solution {
    public long MaxArrayValue(int[] nums) {
        long cur = 0, ans = 0;
        for (int i = nums.Length - 1; i >= 0; i--) {
            cur = nums[i] <= cur ? cur + nums[i] : nums[i];
            ans = Math.Max(ans, cur);
        }
        return ans;
    }
}

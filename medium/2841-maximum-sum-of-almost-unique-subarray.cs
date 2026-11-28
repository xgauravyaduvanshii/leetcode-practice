// LeetCode 2841. Maximum Sum of Almost Unique Subarray — Medium
// https://leetcode.com/problems/maximum-sum-of-almost-unique-subarray/
// Submission 2205351680 — Accepted, C#
//
// My thinking: same idea as the Python version — slide a
// window of length k, track the running sum and the number
// of distinct values, and keep the best sum over windows
// with at least m distinct values.
public class Solution {
    public long MaxSum(IList<int> nums, int m, int k) {
        var counts = new Dictionary<int, int>();
        long total = 0;
        for (int i = 0; i < k; i++) {
            total += nums[i];
            counts[nums[i]] = counts.GetValueOrDefault(nums[i]) + 1;
        }
        long ans = counts.Count >= m ? total : 0;
        for (int i = k; i < nums.Count; i++) {
            int outVal = nums[i - k], inVal = nums[i];
            counts[outVal]--;
            if (counts[outVal] == 0) counts.Remove(outVal);
            counts[inVal] = counts.GetValueOrDefault(inVal) + 1;
            total += inVal - outVal;
            if (counts.Count >= m) ans = Math.Max(ans, total);
        }
        return ans;
    }
}

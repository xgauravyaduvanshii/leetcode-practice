// LeetCode 3804. Number of Centered Subarrays — Medium
// https://leetcode.com/problems/number-of-centered-subarrays/
// Submission 2208561629 — Accepted, C# (1042/1042)
//
// My thinking: a subarray is centered when its sum equals one of its
// own elements. I try every start position and grow the subarray one
// element at a time, keeping a running total and the set of values seen
// so far. After adding each new element I just check whether the total
// is in that set — if it is, this subarray counts. Single elements
// always count, since a lone element equals its own sum.
public class Solution {
    public int CenteredSubarrays(int[] nums) {
        int n = nums.Length;
        int ans = 0;
        for (int i = 0; i < n; i++) {
            long total = 0;
            var seen = new HashSet<long>();
            for (int j = i; j < n; j++) {
                total += nums[j];
                seen.Add(nums[j]);
                if (seen.Contains(total)) ans++;
            }
        }
        return ans;
    }
}

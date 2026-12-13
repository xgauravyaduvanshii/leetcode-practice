// LeetCode 3974. Maximum Total Sum of K Selected Elements — Medium
// https://leetcode.com/problems/maximum-total-sum-of-k-selected-elements/
// Submission 2209115755 — Accepted, C#
//
// My thinking: same idea as the Python version — I pick k elements
// and multiply the picked ones by mul, mul - 1, mul - 2, ... in some
// order, then add the rest unmultiplied. The multipliers are largest
// first, so sorting the numbers largest first and pairing them in
// order is best by the rearrangement idea: the biggest number should
// get the biggest multiplier. Only mul - 1 multipliers are above 1,
// so at most the first min(k, mul - 1) picks are multiplied, and
// every later pick just adds its plain value. The sum is kept in a
// long because the multiplied total can exceed 32 bits.
public class Solution {
    public long MaxSum(int[] nums, int k, int mul) {
        Array.Sort(nums, (a, b) => b.CompareTo(a));
        int m = Math.Min(k, mul - 1);
        long ans = 0;
        for (int i = 0; i < m; i++) {
            ans += (long)nums[i] * (mul - i);
        }
        for (int i = m; i < k; i++) {
            ans += nums[i];
        }
        return ans;
    }
}

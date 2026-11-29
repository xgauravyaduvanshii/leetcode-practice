// LeetCode 2918. Minimum Equal Sum of Two Arrays After Replacing Zeros — Medium
// https://leetcode.com/problems/minimum-equal-sum-of-two-arrays-after-replacing-zeros/
// Submission 2206018530 — Accepted, C#
//
// My thinking: same idea as the Python version — each array's
// smallest sum is its sum plus its zero count (zeros become at
// least 1). The answer is the larger minimum, unless the array
// with no zeros is stuck below the other's minimum.
public class Solution {
    public long MinSum(int[] nums1, int[] nums2) {
        long sum1 = 0, sum2 = 0;
        int zeros1 = 0, zeros2 = 0;
        foreach (int x in nums1) {
            sum1 += x;
            if (x == 0) zeros1++;
        }
        foreach (int x in nums2) {
            sum2 += x;
            if (x == 0) zeros2++;
        }
        long min1 = sum1 + zeros1;
        long min2 = sum2 + zeros2;
        if (zeros1 == 0 && min2 > sum1) return -1;
        if (zeros2 == 0 && min1 > sum2) return -1;
        return Math.Max(min1, min2);
    }
}

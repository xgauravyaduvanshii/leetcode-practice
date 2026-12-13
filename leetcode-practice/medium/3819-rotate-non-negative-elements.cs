// LeetCode 3819. Rotate Non Negative Elements — Medium
// https://leetcode.com/problems/rotate-non-negative-elements/
// Submission 2208579602 — Accepted, C# (1023/1023)
//
// My thinking: only the non-negative elements move, and the negative
// ones stay exactly where they are. I collect the non-negative values
// in order, rotate that list left by k (mod its length, since rotating
// by the full length changes nothing), then write the rotated values
// back into the same non-negative positions. The negatives are never
// touched, so they end up exactly where they started.
public class Solution {
    public int[] RotateElements(int[] nums, int k) {
        int n = nums.Length;
        int m = 0;
        for (int i = 0; i < n; i++) if (nums[i] >= 0) m++;
        if (m == 0) return nums;
        int[] idx = new int[m];
        int[] vals = new int[m];
        int t = 0;
        for (int i = 0; i < n; i++) {
            if (nums[i] >= 0) {
                idx[t] = i;
                vals[t] = nums[i];
                t++;
            }
        }
        k %= m;
        int[] rotated = new int[m];
        for (int i = 0; i < m; i++) rotated[i] = vals[(i + k) % m];
        for (int i = 0; i < m; i++) nums[idx[i]] = rotated[i];
        return nums;
    }
}

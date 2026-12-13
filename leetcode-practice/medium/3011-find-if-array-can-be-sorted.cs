// LeetCode 3011. Find if Array Can Be Sorted — Medium
// https://leetcode.com/problems/find-if-array-can-be-sorted/
// Submission 2206306168 — Accepted, C#
//
// My thinking: same idea as the Python version — only adjacent
// swaps are allowed, and two neighbours can only swap when they
// have the same number of set bits. That splits the array into
// blocks of equal popcount that can never exchange elements, so
// each block can only be sorted within itself. I sort every block
// in place and then check whether the whole array is sorted.
public class Solution {
    public bool CanSortArray(int[] nums) {
        int n = nums.Length;
        int i = 0;
        while (i < n) { int j = i + 1; while (j < n && System.Numerics.BitOperations.PopCount((uint)nums[j]) == System.Numerics.BitOperations.PopCount((uint)nums[i])) { j++; } Array.Sort(nums, i, j - i); i = j; }
        for (int k = 1; k < n; k++) { if (nums[k] < nums[k - 1]) { return false; } }
        return true;
    }
}

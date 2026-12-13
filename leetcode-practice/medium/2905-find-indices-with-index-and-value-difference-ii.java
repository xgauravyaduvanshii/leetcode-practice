// LeetCode 2905. Find Indices With Index and Value Difference II — Medium
// https://leetcode.com/problems/find-indices-with-index-and-value-difference-ii/
// Submission 2205998635 — Accepted, Java
//
// My thinking: same idea as the Python version — for each right
// index i, only the smallest and largest values among the allowed
// left indices can differ enough from nums[i], so I track those
// two and return the first pair that meets both differences.
class Solution {
    public int[] findIndices(int[] nums, int indexDifference, int valueDifference) {
        int n = nums.length;
        int minIdx = 0;
        int maxIdx = 0;
        for (int i = indexDifference; i < n; i++) {
            int j = i - indexDifference;
            if (nums[j] < nums[minIdx]) minIdx = j;
            if (nums[j] > nums[maxIdx]) maxIdx = j;
            if (Math.abs(nums[i] - nums[minIdx]) >= valueDifference) return new int[]{minIdx, i};
            if (Math.abs(nums[i] - nums[maxIdx]) >= valueDifference) return new int[]{maxIdx, i};
        }
        return new int[]{-1, -1};
    }
}

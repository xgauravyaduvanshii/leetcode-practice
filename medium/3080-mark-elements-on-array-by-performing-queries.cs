// LeetCode 3080. Mark Elements on Array by Performing Queries — Medium
// https://leetcode.com/problems/mark-elements-on-array-by-performing-queries/
// Submission 2206418847 — Accepted, C#
//
// My thinking: same idea as the Python version — sort the indices
// once by (value, index) and walk that order with a pointer, so
// each query marks its own index plus up to k smallest unmarked
// elements, while a running sum of the unmarked values answers
// every query. Sums can exceed 32 bits, so they are longs.
public class Solution {
    public long[] UnmarkedSumArray(int[] nums, int[][] queries) {
        int n = nums.Length;
        int[] order = Enumerable.Range(0, n).OrderBy(i => nums[i]).ThenBy(i => i).ToArray();
        bool[] marked = new bool[n];
        long total = 0;
        foreach (int x in nums) total += x;
        long[] ans = new long[queries.Length];
        int p = 0;
        for (int q = 0; q < queries.Length; q++) {
            int idx = queries[q][0];
            int k = queries[q][1];
            if (!marked[idx]) {
                marked[idx] = true;
                total -= nums[idx];
            }
            while (k > 0 && p < n) {
                int j = order[p++];
                if (marked[j]) continue;
                marked[j] = true;
                total -= nums[j];
                k--;
            }
            ans[q] = total;
        }
        return ans;
    }
}

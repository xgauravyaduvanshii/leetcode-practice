// LeetCode 3356. Zero Array Transformation II — Medium
// https://leetcode.com/problems/zero-array-transformation-ii/
// Submission 2207136203 — Accepted, C#
//
// My thinking: same idea as the Python version — with the first k
// queries, each index can be decremented by at most the sum of the vals
// of the queries covering it (each query's amount can be split per index
// however I like), so the array can become all zeros exactly when every
// index's covered sum reaches nums[i]. That check is a difference array
// plus one sweep, and it only gets easier as k grows, so the smallest
// working k is a binary search over k. If even all the queries together
// fall short, the answer is -1; if nums is already all zeros, the
// answer is 0.

public class Solution {
    public int MinZeroArray(int[] nums, int[][] queries) {
        int n = nums.Length;
        bool Works(int k) {
            long[] diff = new long[n + 1];
            for (int i = 0; i < k; i++) {
                int l = queries[i][0], r = queries[i][1], v = queries[i][2];
                diff[l] += v;
                if (r + 1 < n) diff[r + 1] -= v;
            }
            long cur = 0;
            for (int i = 0; i < n; i++) {
                cur += diff[i];
                if (cur < nums[i]) return false;
            }
            return true;
        }
        if (Works(0)) return 0;
        if (!Works(queries.Length)) return -1;
        int lo = 1, hi = queries.Length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (Works(mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}

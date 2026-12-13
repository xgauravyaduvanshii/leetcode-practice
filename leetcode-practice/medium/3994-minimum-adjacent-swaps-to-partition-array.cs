// LeetCode 3994. Minimum Adjacent Swaps to Partition Array — Medium
// https://leetcode.com/problems/minimum-adjacent-swaps-to-partition-array/
// Submission 2209163695 — Accepted, C#
//
// My thinking: only the group of each number matters (below a,
// between a and b, above b), so I replace every number by its group
// 0, 1 or 2 and sort that group array. Sorting by adjacent swaps
// costs exactly the number of inversions, and I count those in one
// pass: each new group-0 element is out of order with every group-1
// and group-2 element seen before it, and each new group-1 element
// is out of order with every group-2 element seen before it. The
// total is taken modulo 1e9 + 7.
public class Solution {
    public int MinAdjacentSwaps(int[] nums, int a, int b) {
        const int MOD = 1000000007;
        long c0 = 0, c1 = 0, c2 = 0, ans = 0;
        // Count inversions of the group array (0: < a, 1: in [a, b], 2: > b);
        // that is the minimum number of adjacent swaps to sort it.
        foreach (int x in nums) {
            if (x < a) {
                ans += c1 + c2;
                c0++;
            } else if (x <= b) {
                ans += c2;
                c1++;
            } else {
                c2++;
            }
        }
        return (int)(ans % MOD);
    }
}

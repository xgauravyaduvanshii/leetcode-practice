// LeetCode 3309. Maximum Possible Number by Binary Concatenation — Medium
// https://leetcode.com/problems/maximum-possible-number-by-binary-concatenation/
// Submission 2207097680 — Accepted, C#
//
// My thinking: same idea as the Python version — with only three numbers
// there are six orders, so I build the binary concatenation for each one
// and keep the largest value it reads as.

public class Solution {
    public int MaxGoodNumber(int[] nums) {
        int best = 0;
        int[][] orders = new int[][] {
            new int[] { 0, 1, 2 },
            new int[] { 0, 2, 1 },
            new int[] { 1, 0, 2 },
            new int[] { 1, 2, 0 },
            new int[] { 2, 0, 1 },
            new int[] { 2, 1, 0 }
        };
        foreach (int[] order in orders) {
            string text = Convert.ToString(nums[order[0]], 2)
                + Convert.ToString(nums[order[1]], 2)
                + Convert.ToString(nums[order[2]], 2);
            int value = Convert.ToInt32(text, 2);
            if (value > best) {
                best = value;
            }
        }
        return best;
    }
}

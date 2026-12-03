// LeetCode 3872. Longest Arithmetic Sequence After Changing At Most One Element — Medium
// https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
// Submission 2208846035 — Accepted, C# (911/911)
//
// My thinking: I precompute, in O(n), how long the arithmetic run ending
// at each index is (left) and how long the run starting at each index is
// (right). Changing one element can extend a run by one at either end,
// so the best run plus one is a starting answer. For each position i I
// also try replacing nums[i] to join the run on its left with the run on
// its right: the new middle value forces the common difference to be
// (nums[i+1] - nums[i-1]) / 2, which must be a whole number, and each
// side only counts if its own run already has that difference — otherwise
// that side contributes just its single neighbour (a truncated join).
// Extending only the left run or only the right run is covered by the
// same per-position checks.
public class Solution {
    public int LongestArithmetic(int[] nums) {
        int n = nums.Length;
        if (n <= 2) return n;

        // left[i]: length of the arithmetic run ending at i.
        int[] left = new int[n];
        left[0] = 1;
        left[1] = 2;
        for (int i = 2; i < n; i++) {
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2])
                left[i] = left[i - 1] + 1;
            else
                left[i] = 2;
        }

        // right[i]: length of the arithmetic run starting at i.
        int[] right = new int[n];
        right[n - 1] = 1;
        right[n - 2] = 2;
        for (int i = n - 3; i >= 0; i--) {
            if (nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1])
                right[i] = right[i + 1] + 1;
            else
                right[i] = 2;
        }

        // Best run unchanged, or extended by one element at either end.
        int answer = Math.Min(n, left.Max() + 1);

        for (int i = 1; i < n - 1; i++) {
            // Replace nums[i] to continue the left run, or the right run.
            answer = Math.Max(answer, left[i - 1] + 1);
            answer = Math.Max(answer, right[i + 1] + 1);

            // Replace nums[i] to join both sides through it.
            int gap = nums[i + 1] - nums[i - 1];
            if (gap % 2 == 0) {
                int diff = gap / 2;
                int leftLen = left[i - 1];
                if (leftLen >= 2 && nums[i - 1] - nums[i - 2] != diff)
                    leftLen = 1;
                int rightLen = right[i + 1];
                if (rightLen >= 2 && nums[i + 2] - nums[i + 1] != diff)
                    rightLen = 1;
                answer = Math.Max(answer, leftLen + 1 + rightLen);
            }
        }

        return Math.Min(answer, n);
    }
}

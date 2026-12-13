// LeetCode 3191. Minimum Operations to Make Binary Array Elements Equal to One I — Medium
// https://leetcode.com/problems/minimum-operations-to-make-binary-array-elements-equal-to-one-i/
// Submission 2206759155 — Accepted, C#
//
// My thinking: same idea as the Python version — sweep left to
// right, flipping the triple starting at i whenever a[i] is 0
// (that choice is forced, since nothing else can fix position
// i); the last two positions are then unchangeable, so -1 if
// either is still 0.

public class Solution {
    public int MinOperations(int[] nums) {
        int ops = 0;
        for (int i = 0; i < nums.Length - 2; i++) {
            if (nums[i] == 0) {
                ops++;
                nums[i] ^= 1;
                nums[i + 1] ^= 1;
                nums[i + 2] ^= 1;
            }
        }
        return nums[nums.Length - 2] == 1 && nums[nums.Length - 1] == 1 ? ops : -1;
    }
}

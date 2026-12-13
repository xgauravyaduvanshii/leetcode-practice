// LeetCode 3523. Make Array Non-decreasing — Medium
// https://leetcode.com/problems/make-array-non-decreasing/
// Submission 2207668948 — Accepted, C# (738/738)
//
// My thinking: same idea as the Python version — scan from right to
// left, keeping a stack of the maximums of the segments already fixed
// on the right. A new value x can stand on its own only if it is at
// most the max of the segment to its right; if that max is smaller
// than x, the two would read as a decrease, so x swallows that segment
// (and any further ones smaller than x) into one merged segment whose
// max is x. The segments left in the stack are the largest possible
// non-decreasing array, so its size is the stack size.
public class Solution {
    public int MaximumPossibleSize(int[] nums) {
        var stack = new List<int>();
        for (int i = nums.Length - 1; i >= 0; i--) {
            int x = nums[i];
            while (stack.Count > 0 && stack[stack.Count - 1] < x) {
                stack.RemoveAt(stack.Count - 1);
            }
            stack.Add(x);
        }
        return stack.Count;
    }
}

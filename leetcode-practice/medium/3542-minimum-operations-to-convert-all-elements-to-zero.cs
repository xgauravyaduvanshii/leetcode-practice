// LeetCode 3542. Minimum Operations to Convert All Elements to Zero — Medium
// https://leetcode.com/problems/minimum-operations-to-convert-all-elements-to-zero/
// Submission 2207694619 — Accepted, C# (968/968)

// My thinking: same idea as the Python version — one operation can
// only clear the minimum of the subarray it picks, and a subarray
// holding a zero can clear nothing at all, so zeros split the array
// into independent blocks. Inside a block I scan left to right
// keeping a stack of strictly increasing values I have already paid
// an operation for. A new value x pops every larger value off the
// stack; if x is still on the stack it is already covered by an
// earlier operation, and if not, x needs one fresh operation of its
// own and goes on the stack. Each value is pushed and popped at most
// once, so the whole scan is linear.
public class Solution {
    public int MinOperations(int[] nums) {
        var stack = new Stack<int>();
        int ans = 0;
        foreach (int x in nums) {
            while (stack.Count > 0 && stack.Peek() > x) {
                stack.Pop();
            }
            if (x == 0) {
                continue;
            }
            if (stack.Count == 0 || stack.Peek() < x) {
                stack.Push(x);
                ans++;
            }
        }
        return ans;
    }
}

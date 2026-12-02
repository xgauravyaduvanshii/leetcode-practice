// LeetCode 3676. Count Bowl Subarrays — Medium
// https://leetcode.com/problems/count-bowl-subarrays/
// Submission 2208083140 — Accepted, Java (1002/1002)
//
// My thinking: same idea as the Python version — a subarray
// is a bowl when both ends are strictly greater than
// everything between them, so for a fixed right end r the
// left end l must be a greater element to the left with
// nothing in between reaching up to it. Scanning left to
// right with a strictly decreasing stack of indices keeps
// exactly the candidates: when nums[r] arrives, every
// smaller element on the stack is popped — each popped index
// l forms a bowl with r whenever the gap is at least 2
// (length at least 3). After popping, the remaining stack
// top (if any) is the first element to the left that is
// greater than nums[r], and it also forms a bowl with r
// whenever the gap is at least 2. Each bowl is counted
// exactly once, at its right endpoint, and the total is a
// long because it can exceed the int range. O(n) time,
// O(n) extra space.
import java.util.ArrayDeque;
import java.util.Deque;

class Solution {
    public long bowlSubarrays(int[] nums) {
        Deque<Integer> stack = new ArrayDeque<>();
        long count = 0;
        for (int r = 0; r < nums.length; r++) {
            while (!stack.isEmpty() && nums[stack.peek()] < nums[r]) {
                int left = stack.pop();
                if (r - left >= 2) {
                    count++;
                }
            }
            if (!stack.isEmpty() && r - stack.peek() >= 2) {
                count++;
            }
            stack.push(r);
        }
        return count;
    }
}

// LeetCode 2938. Separate Black and White Balls — Medium
// https://leetcode.com/problems/separate-black-and-white-balls/
// Submission 2206044055 — Accepted, C#
//
// My thinking: same idea as the Python version — every '0' has to
// hop left past each '1' before it, so I count the 1s seen so far
// and add that count for every 0.
public class Solution {
    public long MinimumSteps(string s) {
        long ones = 0, ans = 0;
        foreach (char ch in s) {
            if (ch == '1') ones++;
            else ans += ones;
        }
        return ans;
    }
}

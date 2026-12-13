// LeetCode 3005. Count Elements With Maximum Frequency — Easy
// https://leetcode.com/problems/count-elements-with-maximum-frequency/
// Submission 2206230877 — Accepted, Java
//
// My thinking: same idea as the Python version — count how often
// each number appears, find the highest frequency, and add up the
// counts of every number that reaches it. The values are at most
// 100, so a plain frequency array does the counting.
class Solution {
    public int maxFrequencyElements(int[] nums) {
        int[] freq = new int[101];
        for (int x : nums) freq[x]++;
        int best = 0;
        for (int v : freq) best = Math.max(best, v);
        int ans = 0;
        for (int v : freq) if (v == best) ans += v;
        return ans;
    }
}

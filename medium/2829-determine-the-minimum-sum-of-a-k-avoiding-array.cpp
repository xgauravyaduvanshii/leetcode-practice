// LeetCode 2829. Determine the Minimum Sum of a k-avoiding Array — Medium
// https://leetcode.com/problems/determine-the-minimum-sum-of-a-k-avoiding-array/
// Submission 2205335617 — Accepted, C++
//
// My thinking: same construction as the Python version —
// take 1..k/2, then k, k+1, ... until n numbers. Both parts
// are arithmetic series, so the sum is a closed form.
class Solution {
public:
    int minimumSum(int n, int k) {
        int take = min(n, k / 2);
        int total = take * (take + 1) / 2;
        int rest = n - take;
        total += rest * k + rest * (rest - 1) / 2;
        return total;
    }
};

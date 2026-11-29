// LeetCode 2870. Minimum Number of Operations to Make Array Empty — Medium
// https://leetcode.com/problems/minimum-number-of-operations-to-make-array-empty/
// Submission 2205947696 — Accepted, Java
//
// My thinking: same idea as the Python version — count each value
// separately, since an operation only ever touches one value. A
// count of 1 can never be removed, so the answer is -1; any other
// count f takes (f + 2) / 3 operations.
class Solution {
    public int minOperations(int[] nums) {
        Map<Integer, Integer> freq = new HashMap<>();
        for (int x: nums) freq.put(x, freq.getOrDefault(x, 0) + 1);
        int ops = 0;
        for (int f: freq.values()) {
            if (f == 1) return -1;
            ops += (f + 2) / 3;
        }
        return ops;
    }
}

// LeetCode 2997. Minimum Number of Operations to Make Array XOR Equal to K — Medium
// https://leetcode.com/problems/minimum-number-of-operations-to-make-array-xor-equal-to-k/
// Submission 2206273788 — Accepted, Java
//
// My thinking: same idea as the Python version — flipping one bit
// of one number flips exactly one bit of the array's total XOR, so
// the number of operations I need is just the number of bit
// positions where the current XOR of the whole array differs from
// k. I XOR all the numbers together, XOR with k, and count the set
// bits.
class Solution {
    public int minOperations(int[] nums, int k) {
        int x = 0;
        for (int v : nums) x ^= v;
        return Integer.bitCount(x ^ k);
    }
}

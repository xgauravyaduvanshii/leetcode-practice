// LeetCode 3066. Minimum Operations to Exceed Threshold Value II — Medium
// https://leetcode.com/problems/minimum-operations-to-exceed-threshold-value-ii/
// Submission 2206406280 — Accepted, Java
//
// My thinking: same idea as the Python version — a min-heap always
// yields the two smallest numbers, which I combine into 2*min +
// max until the smallest element reaches k. The values can grow
// past 32 bits, so the heap holds longs.
class Solution {
    public int minOperations(int[] nums, int k) {
        PriorityQueue<Long> pq = new PriorityQueue<>();
        for (int x : nums) pq.add((long) x);
        int ops = 0;
        while (pq.peek() < k) {
            long x = pq.poll();
            long y = pq.poll();
            pq.add(x * 2 + y);
            ops++;
        }
        return ops;
    }
}

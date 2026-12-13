// LeetCode 3362. Zero Array Transformation III (Medium)
// https://leetcode.com/problems/zero-array-transformation-iii/
// Submission 2207243728 -- Accepted, Java

import java.util.Arrays;
import java.util.Comparator;
import java.util.PriorityQueue;

class Solution {
    public int maxRemoval(int[] nums, int[][] queries) {
        // My thinking:
        // A query can knock 1 off every index inside its range, and it
        // can do that independently at each index, so at position i
        // what matters is simply how many chosen queries cover i -- I
        // need at least nums[i] of them. I sweep left to right, keeping
        // the queries that start at or before i in a max-heap keyed by
        // right end. Whenever the coverage so far is short of nums[i],
        // I spend the query that reaches furthest to the right, because
        // it helps the most positions still ahead; a query that ends
        // before i is useless and gets dropped. If the heap runs dry
        // while I am still short, no set of queries can zero the array.
        // Every query I spend is one I cannot remove, so the answer is
        // the total number of queries minus the number spent.
        Arrays.sort(queries, Comparator.comparingInt(q -> q[0]));
        int n = nums.length;
        // diff[r + 1] -= 1 when a query ending at r is spent, so the
        // running coverage drops back once we pass its right end.
        int[] diff = new int[n + 1];
        PriorityQueue<Integer> heap = new PriorityQueue<>(Comparator.reverseOrder());
        int used = 0;
        int cover = 0;
        int qi = 0;
        for (int i = 0; i < n; i++) {
            cover += diff[i];
            while (qi < queries.length && queries[qi][0] <= i) {
                heap.offer(queries[qi][1]);
                qi++;
            }
            while (!heap.isEmpty() && heap.peek() < i) {
                heap.poll();
            }
            while (cover < nums[i]) {
                // Drop queries that ended before i: they do not cover
                // this position and must never be spent on it.
                while (!heap.isEmpty() && heap.peek() < i) {
                    heap.poll();
                }
                if (heap.isEmpty()) {
                    return -1;
                }
                int r = heap.poll();
                cover++;
                diff[r + 1]--;
                used++;
            }
        }
        return queries.length - used;
    }
}

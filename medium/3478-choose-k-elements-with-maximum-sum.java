// LeetCode 3478. Choose K Elements With Maximum Sum — Medium
// https://leetcode.com/problems/choose-k-elements-with-maximum-sum/
// Submission 2207456867 — Accepted, Java

// My thinking: for index i only the indices with a smaller nums1 count,
// so I sort all indices by nums1 and sweep from smallest to largest,
// keeping the best nums2 values seen so far in a min-heap of at most k
// entries plus their running sum. Indices sharing the same nums1 value
// must not see each other, so I answer a whole equal-value group from
// the heap first and only then push the group's nums2 values into it.
// Each nums2 value enters and leaves the heap once, giving O(n log k).
import java.util.Arrays;
import java.util.PriorityQueue;

class Solution {
    public long[] findMaxSum(int[] nums1, int[] nums2, int k) {
        int n = nums1.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Integer.compare(nums1[a], nums1[b]));
        long[] ans = new long[n];
        PriorityQueue<Long> heap = new PriorityQueue<>(); // chosen nums2 values, at most k
        long sum = 0;
        int i = 0;
        while (i < n) {
            int j = i;
            while (j < n && nums1[order[j]] == nums1[order[i]]) j++;
            // Answer the whole equal-nums1 group before adding its values.
            for (int t = i; t < j; t++) ans[order[t]] = sum;
            for (int t = i; t < j; t++) {
                long v = nums2[order[t]];
                if (heap.size() < k) {
                    heap.offer(v);
                    sum += v;
                } else if (k > 0 && v > heap.peek()) {
                    sum += v - heap.poll();
                    heap.offer(v);
                }
            }
            i = j;
        }
        return ans;
    }
}

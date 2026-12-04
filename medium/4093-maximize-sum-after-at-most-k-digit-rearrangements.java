// LeetCode 4093. Maximize Sum After At Most K Digit Rearrangements — Medium
// https://leetcode.com/problems/maximize-sum-after-at-most-k-digit-rearrangements/
// Submission 2209473036 — Accepted, Java
//
// My thinking: same idea as the Python version — rearranging one
// element's digits can only help that element, and its best form is
// its digits sorted descending, so each element has an independent
// gain (best minus current), and the gains do not interact. I take
// the largest gains from at most k rearrangements, skipping any that
// are not positive.
class Solution {
    public long maximizeSum(int[] nums, int k) {
        long total = 0;
        java.util.List<Long> gains = new java.util.ArrayList<>();
        for (int x : nums) {
            total += x;
            char[] d = String.valueOf(x).toCharArray();
            java.util.Arrays.sort(d);
            StringBuilder sb = new StringBuilder();
            for (int i = d.length - 1; i >= 0; i--) sb.append(d[i]);
            long best = Long.parseLong(sb.toString());
            gains.add(best - x);
        }
        gains.sort(java.util.Collections.reverseOrder());
        for (int i = 0; i < Math.min(k, gains.size()); i++) {
            if (gains.get(i) > 0) total += gains.get(i);
        }
        return total;
    }
}

// LeetCode 3824. Minimum K to Reduce Array Within Limit — Medium
// https://leetcode.com/problems/minimum-k-to-reduce-array-within-limit/
// Submission 2208583780 — Accepted, Java (1004/1004)
//
// My thinking: for a fixed k, reducing x to non-positive takes
// ceil(x / k) operations, so the total cost is the sum of those
// ceilings over all elements. That cost shrinks as k grows, so the
// predicate "total cost <= k^2" is monotone in k and I can binary
// search the smallest k that satisfies it. The answer is at most
// max(nums) (k = max(nums) costs at most n <= k^2 for the given
// bounds, and 317 covers the small-k edge), so the search range is
// [1, max(max(nums), 317)]. The sum is accumulated in a long and
// short-circuits once it exceeds k^2, since the ceiling values can
// be large.
class Solution {
    public int minimumK(int[] nums) {
        int max = 0;
        for (int x : nums) max = Math.max(max, x);
        int lo = 1, hi = Math.max(max, 317);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (ok(nums, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean ok(int[] nums, int k) {
        long sum = 0;
        for (int x : nums) {
            sum += (x + k - 1) / k;
            if (sum > (long) k * k) return false;
        }
        return sum <= (long) k * k;
    }
}

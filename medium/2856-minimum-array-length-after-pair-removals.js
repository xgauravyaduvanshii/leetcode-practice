// LeetCode 2856. Minimum Array Length After Pair Removals — Medium
// https://leetcode.com/problems/minimum-array-length-after-pair-removals/
// Submission 2205450558 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — the array is
// sorted, so k pairs are removable exactly when the k smallest
// elements are each smaller than the k largest ones. That test
// only gets harder as k grows, so I binary-search the largest
// removable k and the answer is n - 2k.
/**
 * @param {number[]} nums
 * @return {number}
 */
var minLengthAfterRemovals = function(nums) {
    const n = nums.length;
    let lo = 0, hi = Math.floor(n / 2);
    const can = (k) => {
        for (let i = 0; i < k; i++) {
            if (!(nums[i] < nums[n - k + i])) return false;
        }
        return true;
    };
    while (lo < hi) {
        const mid = Math.floor((lo + hi + 1) / 2);
        if (can(mid)) lo = mid;
        else hi = mid - 1;
    }
    return n - 2 * lo;
};

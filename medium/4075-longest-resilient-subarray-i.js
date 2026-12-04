// LeetCode 4075. Longest Resilient Subarray I — Medium
// https://leetcode.com/problems/longest-resilient-subarray-i/
// Submission 2209446697 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — deleting one element
// from a subarray must leave a sum divisible by k, for every
// position. That forces all elements of the subarray to share the
// same remainder r mod k, and the total to satisfy (length-1)*r == 0
// (mod k). I scan the maximal blocks of equal remainder; a block
// with r = 0 contributes its whole length, and otherwise, with
// m = k / gcd(r, k), the longest resilient piece inside a block of
// length L is 1 + ((L-1)/m)*m.
/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number}
 */
var resilientSubarray = function(nums, k) {
    const gcd = (a, b) => b === 0 ? a : gcd(b, a % b);
    let ans = 1;
    const n = nums.length;
    let i = 0;
    while (i < n) {
        const r = ((nums[i] % k) + k) % k;
        let j = i;
        while (j < n && ((nums[j] % k) + k) % k === r) j++;
        const length = j - i;
        if (r === 0) {
            ans = Math.max(ans, length);
        } else {
            const m = k / gcd(r, k);
            ans = Math.max(ans, 1 + Math.floor((length - 1) / m) * m);
        }
        i = j;
    }
    return ans;
};

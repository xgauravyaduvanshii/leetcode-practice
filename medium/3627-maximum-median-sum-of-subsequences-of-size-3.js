// LeetCode 3627. Maximum Median Sum of Subsequences of Size 3 — Medium
// https://leetcode.com/problems/maximum-median-sum-of-subsequences-of-size-3/
// Submission 2207986248 — Accepted, JavaScript (747/747)
//
// My thinking: same idea as the Python version — sort the array
// and think greedily about what a median can be. In each triple
// the median is the middle value, so to make a median large I
// pair it with one larger element (which never becomes a median
// itself) and one smaller element (a cheap filler). With n = 3k
// there are k medians; the k largest elements are best spent as
// the "one larger" partners, which leaves the medians as the
// next k elements down: after sorting, the medians are exactly
// the elements at indices k, k+2, k+4, ..., k+2(k-1). Their sum
// is the maximum.
var maximumMedianSum = function(nums) {
    nums.sort((a, b) => a - b);
    const k = nums.length / 3;
    let sum = 0;
    for (let i = 0; i < k; i++) sum += nums[k + 2 * i];
    return sum;
};

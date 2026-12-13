// LeetCode 3513. Number of Unique XOR Triplets I — Medium
// https://leetcode.com/problems/number-of-unique-xor-triplets-i/
// Submission 2207557604 — Accepted, JavaScript (785/785)
//
// My thinking: same idea as the Python version — nums is a
// permutation of 1..n, so every element is below 2^k where k is the
// bit length of n, and the XOR of three such elements is also below
// 2^k. With n >= 3 the numbers 1..n contain enough bit patterns that
// every value from 0 to 2^k - 1 shows up as some a ^ b ^ c, so the
// answer is exactly 2^k. With fewer than 3 elements there are only n
// triplets, giving exactly n distinct values.
var uniqueXorTriplets = function(nums) {
    const n = nums.length;
    if (n < 3) return n;
    return 1 << (Math.floor(Math.log2(n)) + 1);
};

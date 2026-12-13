# LeetCode 3513. Number of Unique XOR Triplets I — Medium
# https://leetcode.com/problems/number-of-unique-xor-triplets-i/
# Submission 2207556988 — Accepted, Python3 (785/785)
#
# My thinking: nums is a permutation of 1..n, so every element is
# below 2^k where k is the bit length of n, and the XOR of three such
# elements is also below 2^k. With n >= 3 the numbers 1..n contain
# enough bit patterns that every value from 0 to 2^k - 1 shows up as
# some a ^ b ^ c — for example 0 = 1 ^ 2 ^ 3, and the top bit can be
# supplied by any element that has it. So the answer is exactly 2^k.
# With fewer than 3 elements there are only n triplets (with repeats),
# giving n distinct values at most, and in fact exactly n.
class Solution:
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 3:
            return n
        return 1 << n.bit_length()

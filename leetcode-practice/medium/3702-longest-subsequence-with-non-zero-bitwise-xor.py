# LeetCode 3702. Longest Subsequence With Non-Zero Bitwise XOR — Medium
# https://leetcode.com/problems/longest-subsequence-with-non-zero-bitwise-xor/
# Submission 2208186645 — Accepted, Python3 (1003/1003)
#
# My thinking: the XOR of the whole array is the only thing
# that matters. If the XOR of all the numbers is already
# non-zero, the whole array is a valid subsequence, so the
# answer is n. Otherwise the total XOR is 0: dropping any
# single non-zero element x leaves a subsequence whose XOR
# is exactly x (because the dropped element was the only
# thing cancelling it out), which is non-zero, so the
# answer is n - 1 whenever such an element exists. And if
# every element is 0, every subsequence XORs to 0, so the
# answer is 0. O(n) time, O(1) extra space.
class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        total = 0
        has_nonzero = False
        for value in nums:
            total ^= value
            if value != 0:
                has_nonzero = True
        if total != 0:
            return len(nums)
        if has_nonzero:
            return len(nums) - 1
        return 0

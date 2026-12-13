# LeetCode 3685. Subsequence Sum After Capping Elements — Medium
# https://leetcode.com/problems/subsequence-sum-after-capping-elements/
# Submission 2208109439 — Accepted, Python3 (794/794)
#
# My thinking: for a cap x, every element larger than x
# contributes exactly x, and every element at most x
# contributes its own value. So if t is the number of
# elements larger than x, the question is whether k can be
# written as m * x plus a subset sum of the small elements,
# for some m between 0 and t. I sweep x from 1 to n,
# keeping a bitset of the subset sums achievable with the
# elements seen so far (those with value at most x); each
# time x grows, the elements equal to x join the bitset with
# one shift-and-or each, masked to k so the bitset stays
# small. Then answer[x - 1] is true exactly when some m in
# 0..min(t, k // x) makes k - m * x an achievable subset
# sum. The bitset update is a 0/1 knapsack step (each element
# used at most once), and m is bounded by k // x because
# m * x cannot exceed k. O(n * (k / wordsize + k / x)) time,
# O(k) extra space.
class Solution:
    def subsequenceSumAfterCapping(self, nums: List[int], k: int) -> List[bool]:
        n = len(nums)
        counts = {}
        for value in nums:
            counts[value] = counts.get(value, 0) + 1
        mask = (1 << (k + 1)) - 1
        bits = 1  # only sum 0 is achievable so far
        small = 0
        answer = []
        for x in range(1, n + 1):
            for _ in range(counts.get(x, 0)):
                bits |= bits << x
                bits &= mask
                small += 1
            t = n - small
            ok = False
            for m in range(min(t, k // x) + 1):
                if (bits >> (k - m * x)) & 1:
                    ok = True
                    break
            answer.append(ok)
        return answer

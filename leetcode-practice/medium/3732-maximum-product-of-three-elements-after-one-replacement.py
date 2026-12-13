# LeetCode 3732. Maximum Product of Three Elements After One Replacement — Medium
# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/
# Submission 2208210603 — Accepted, Python3 (821/821)
#
# My thinking: I must replace exactly one element with a
# value in [-100000, 100000] and then take the best product
# of three distinct positions. Take the two elements with
# the largest absolute values, say a and b. Replacing an
# element outside that pair with +100000 when a * b is
# positive, or -100000 when it is negative, gives the
# triple 100000 * |a| * |b|. Nothing else can beat that:
# any triple not using the replacement has a third factor
# of absolute value at most 100000 and its other two
# factors are at most |a| and |b| in absolute value, and
# any triple using the replacement with a smaller pair is
# smaller too. So the answer is 100000 * |a| * |b|.
# O(n) time, O(1) extra space.
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        largest = sorted(nums, key=abs, reverse=True)[:2]
        a, b = largest
        return 100000 * abs(a) * abs(b)

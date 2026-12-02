# LeetCode 3645. Maximum Total from Optimal Activation Order — Medium
# https://leetcode.com/problems/maximum-total-from-optimal-activation-order/
# Submission 2208016028 — Accepted, Python3 (964/964)
#
# My thinking: an element with limit j can only be activated
# while fewer than j elements are active, and once x elements
# are active every element with limit at most x is dead for
# good — so from a group of elements sharing limit j, at most
# min(j, m) of its m elements can ever be taken, and taking the
# largest ones is clearly best. Groups do not interfere with
# each other except through the shared active count, and the
# count bound above already accounts for it: activate each
# group's chosen elements while the active count is still below
# their limit, smallest limit first. So I group values by
# limit, sort each group descending, and sum its top
# min(j, m) values. O(n log n) time, O(n) extra space.
class Solution:
    def maxTotal(self, value: List[int], limit: List[int]) -> int:
        groups = {}
        for v, lim in zip(value, limit):
            groups.setdefault(lim, []).append(v)
        total = 0
        for lim, vals in groups.items():
            vals.sort(reverse=True)
            total += sum(vals[:min(lim, len(vals))])
        return total

# LeetCode 3638. Maximum Balanced Shipments — Medium
# https://leetcode.com/problems/maximum-balanced-shipments/
# Submission 2208004702 — Accepted, Python3 (758/758)
#
# My thinking: a shipment ending at i is balanced exactly when
# some parcel before i inside it is heavier than weight[i] — the
# last parcel must be strictly lighter than the shipment's max.
# So the latest start that can work is the nearest previous index
# j with weight[j] > weight[i]: any start after j has every parcel
# at most weight[i] and can never be balanced, while any earlier
# start is also balanced but leaves no more parcels free than
# starting at j. A strictly decreasing monotonic stack finds
# that j for every i in one pass (pop while the stack top is at
# most weight[i]). Then best[t] = max balanced shipments using
# the first t parcels: either skip parcel i (best[i]) or end a
# shipment at i starting at j (best[j] + 1). O(n) time, O(n)
# extra space.
class Solution:
    def maxBalancedShipments(self, weight: List[int]) -> int:
        n = len(weight)
        # prev[i] = nearest previous index j with weight[j] > weight[i].
        prev = [-1] * n
        stack = []
        for i, w in enumerate(weight):
            while stack and weight[stack[-1]] <= w:
                stack.pop()
            prev[i] = stack[-1] if stack else -1
            stack.append(i)
        best = [0] * (n + 1)
        for i in range(n):
            best[i + 1] = best[i]
            j = prev[i]
            if j >= 0:
                best[i + 1] = max(best[i + 1], best[j] + 1)
        return best[n]

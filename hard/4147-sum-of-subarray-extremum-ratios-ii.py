# LeetCode 4147. Sum of Subarray Extremum Ratios II — Hard
# https://leetcode.com/problems/sum-of-subarray-extremum-ratios-ii/
# Submission 2220843782 — Accepted, Python3
#
# My thinking: divide and conquer. For subarrays crossing the
# midpoint, the right side's running max only grows and its
# running min only shrinks, so for a fixed left part there are
# two cut points: where the right max catches up and where the
# right min drops below. That splits the right side into three
# zones (both extremes from the left, one from each side, both
# from the right), and prefix sums of right max, 1/right min
# and right max/right min answer each zone in O(1) after a
# binary search. Total O(n log n).

from bisect import bisect_left
import sys

sys.setrecursionlimit(100000)


class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        def solve(left: int, right: int) -> float:
            if right - left == 1:
                return 1.0
            mid = (left + right) // 2
            total = solve(left, mid) + solve(mid, right)
            right_max = []
            right_min = []
            cur_max = cur_min = nums[mid]
            for j in range(mid, right):
                cur_max = max(cur_max, nums[j])
                cur_min = min(cur_min, nums[j])
                right_max.append(cur_max)
                right_min.append(cur_min)
            m = len(right_max)
            pref_max = [0.0] * (m + 1)
            pref_inv_min = [0.0] * (m + 1)
            pref_ratio = [0.0] * (m + 1)
            for j in range(m):
                pref_max[j + 1] = pref_max[j] + right_max[j]
                pref_inv_min[j + 1] = pref_inv_min[j] + 1.0 / right_min[j]
                pref_ratio[j + 1] = pref_ratio[j] + right_max[j] / right_min[j]
            neg_min = [-x for x in right_min]
            cur_max = cur_min = nums[mid - 1]
            for i in range(mid - 1, left - 1, -1):
                cur_max = max(cur_max, nums[i])
                cur_min = min(cur_min, nums[i])
                p = bisect_left(right_max, cur_max)
                q = bisect_left(neg_min, -cur_min)
                a = min(p, q)
                b = max(p, q)
                total += a * (cur_max / cur_min)
                if p < q:
                    total += (pref_max[q] - pref_max[p]) / cur_min
                elif q < p:
                    total += cur_max * (pref_inv_min[p] - pref_inv_min[q])
                total += pref_ratio[m] - pref_ratio[b]
            return total

        return solve(0, len(nums)) if nums else 0.0

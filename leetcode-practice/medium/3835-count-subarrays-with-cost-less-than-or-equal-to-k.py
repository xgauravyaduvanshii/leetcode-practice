# LeetCode 3835. Count Subarrays With Cost Less Than or Equal to K — Medium
# https://leetcode.com/problems/count-subarrays-with-cost-less-than-or-equal-to-k/
# Submission 2208694475 — Accepted, Python3 (812/812)
#
# My thinking: the cost of a subarray only grows when the window gets
# wider — both the range (max - min) and the length are non-decreasing
# as the right end moves out — so once a window costs more than k,
# every wider window starting at the same left end costs more too.
# That monotonicity is what makes a sliding window work: I grow the
# right end one step at a time and shrink the left end just until the
# window is affordable again. Two monotonic deques track the window's
# max and min in O(1) each (one decreasing, one increasing, both
# holding indices and dropping anything that leaves the window), so
# each element is pushed and popped at most once. With the window
# [left..right] affordable, every subarray ending at right that starts
# at left or later is affordable too, which is (right - left + 1)
# subarrays — I add that count and move on.
from collections import deque
from typing import List


class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        max_deque = deque()  # indices, nums values strictly decreasing
        min_deque = deque()  # indices, nums values strictly increasing
        ans = 0
        left = 0
        for right, x in enumerate(nums):
            while max_deque and nums[max_deque[-1]] <= x:
                max_deque.pop()
            max_deque.append(right)
            while min_deque and nums[min_deque[-1]] >= x:
                min_deque.pop()
            min_deque.append(right)
            while (nums[max_deque[0]] - nums[min_deque[0]]) * (right - left + 1) > k:
                if max_deque[0] == left:
                    max_deque.popleft()
                if min_deque[0] == left:
                    min_deque.popleft()
                left += 1
            ans += right - left + 1
        return ans

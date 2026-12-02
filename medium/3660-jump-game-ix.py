# LeetCode 3660. Jump Game IX — Medium
# https://leetcode.com/problems/jump-game-ix/
# Submission 2208050098 — Accepted, Python3 (1002/1002)
#
# My thinking: a forward jump must go to a smaller value and a
# backward jump to a larger one, so the only way to reach a
# bigger value is to first walk right to a small value and then
# jump back left over it. Consider the cut between i and i + 1:
# if every value on the left is at most every value on the
# right (prefix max up to i <= suffix min from i + 1), no jump
# can ever cross that cut — a forward jump from the left would
# need a smaller value on the right, and a backward jump from
# the right would need a larger value on the left, and neither
# exists. So the array splits into independent segments at
# those cuts, and inside one segment every index can reach the
# segment's maximum: walk right to the segment's minimum (each
# step goes to a smaller-or-equal value, and equal values are
# reachable by staying), then jump back left to the maximum.
# The answer for each index is its segment's maximum, which is
# the prefix max at the segment's right end. O(n) time, O(n)
# extra space for the prefix/suffix arrays.
class Solution:
    def maxValue(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix_max = [0] * n
        running = nums[0]
        for i, value in enumerate(nums):
            running = max(running, value)
            prefix_max[i] = running
        suffix_min = [0] * n
        running = nums[-1]
        for i in range(n - 1, -1, -1):
            running = min(running, nums[i])
            suffix_min[i] = running
        ans = [0] * n
        start = 0
        for i in range(n - 1):
            if prefix_max[i] <= suffix_min[i + 1]:
                for j in range(start, i + 1):
                    ans[j] = prefix_max[i]
                start = i + 1
        for j in range(start, n):
            ans[j] = prefix_max[n - 1]
        return ans

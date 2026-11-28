# LeetCode 2772. Apply Operations to Make All Array Elements Equal to Zero — Medium
# https://leetcode.com/problems/apply-operations-to-make-all-array-elements-equal-to-zero/
# Submission 2205266946 — Accepted, Python3
#
# My thinking: work left to right. Only operations starting
# at i can still fix position i (earlier ones are already
# decided, later ones start too far right), so the remaining
# value at i forces exactly that many operations starting
# here — impossible when it is negative, or when i is too
# close to the end for a length-k operation. A difference
# array tracks when each batch of operations stops applying.
class Solution:
    def checkArray(self, nums: list[int], k: int) -> bool:
        n = len(nums)
        diff = [0] * (n + 1)
        cur = 0
        for i in range(n):
            cur += diff[i]
            need = nums[i] + cur
            if need < 0:
                return False
            if need > 0:
                if i + k > n:
                    return False
                cur -= need
                diff[i + k] += need
        return True

# LeetCode 4128. Weighted Range Sum Queries — Hard
# https://leetcode.com/problems/weighted-range-sum-queries/
# Submission 2209670936 — Accepted, Python3 (981/981 testcases)
#
# My thinking: the weighted sum over [l, r] is 1*nums[l] + 2*nums[l+1]
# and so on, which equals the sum of (j+1)*nums[j] over the range
# minus l times the plain sum of nums[j] over the range. Two Fenwick
# trees — one holding the values and one holding (index+1)*value —
# give me both range sums and point updates in log time, so each
# query is answered by combining the two trees.
class Solution:
    def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        bit1 = [0] * (n + 1)
        bit2 = [0] * (n + 1)

        def add(bit: list[int], i: int, delta: int) -> None:
            i += 1
            while i <= n:
                bit[i] += delta
                i += i & -i

        def prefix(bit: list[int], i: int) -> int:
            total = 0
            i += 1
            while i > 0:
                total += bit[i]
                i -= i & -i
            return total

        def range_sum(bit: list[int], left: int, right: int) -> int:
            result = prefix(bit, right)
            if left > 0:
                result -= prefix(bit, left - 1)
            return result

        for j, value in enumerate(nums):
            add(bit1, j, value)
            add(bit2, j, (j + 1) * value)

        answer = []
        for query in queries:
            if query[0] == 1:
                _, idx, val = query
                delta = val - nums[idx]
                nums[idx] = val
                add(bit1, idx, delta)
                add(bit2, idx, (idx + 1) * delta)
            else:
                _, left, right = query
                answer.append(range_sum(bit2, left, right) - left * range_sum(bit1, left, right))
        return answer

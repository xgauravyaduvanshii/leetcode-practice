# LeetCode 3976. Maximum Subarray Sum After Multiplier — Medium
# https://leetcode.com/problems/maximum-subarray-sum-after-multiplier/
# Submission 2209124212 — Accepted, Ruby
#
# My thinking: same idea as the Python version — I must pick exactly
# one subarray and multiply (or divide) every number in it by k, then
# take the best subarray sum of the changed array — the operated block
# and the answer subarray may be different. Scanning left to right I
# keep four best sums for subarrays ending at the current element:
# dp0 with the operation not yet used inside this subarray, dp1 with
# a multiplied block ending here, dp2 with a divided block ending
# here, and dp3 with the operated block already finished so this
# element stays plain. Each state either starts a fresh subarray here
# or extends the matching previous state. Ruby's integer division
# already truncates toward zero, so the divide is a plain x / k. The
# answer is the best of the four states over all positions.
# @param {Integer[]} nums
# @param {Integer} k
# @return {Integer}
def max_subarray_sum(nums, k)
    neg = -10**18
    x0 = nums[0]
    dp0 = x0
    dp1 = x0 * k
    dp2 = x0 >= 0 ? x0 / k : -((-x0) / k)
    dp3 = neg
    ans = [dp0, dp1, dp2].max
    nums[1..-1].each do |x|
        m = x * k
        d = x >= 0 ? x / k : -((-x) / k)
        ndp0 = [x, dp0 + x].max
        ndp1 = [m, dp0 + m, dp1 + m].max
        ndp2 = [d, dp0 + d, dp2 + d].max
        ndp3 = [dp1 + x, dp2 + x, dp3 + x].max
        dp0, dp1, dp2, dp3 = ndp0, ndp1, ndp2, ndp3
        ans = [ans, dp0, dp1, dp2, dp3].max
    end
    ans
end

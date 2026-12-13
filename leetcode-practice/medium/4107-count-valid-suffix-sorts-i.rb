# LeetCode 4107. Count Valid Suffix Sorts I — Medium
# https://leetcode.com/problems/count-valid-suffix-sorts-i/
# Submission 2209499184 — Accepted, Ruby
#
# My thinking: same idea as the Python version — sorting a suffix in
# non-increasing order can only produce target if the two arrays have
# the same multiset. Let p be the length of the common prefix (the
# prefix must stay untouched) and q the start of the longest
# non-increasing suffix of target (the sorted suffix must already be
# non-increasing). A start i works exactly when q <= i <=
# min(p, n-1), so the count is hi - q + 1, or 0 when q > hi.
# @param {Integer[]} nums
# @param {Integer[]} target
# @return {Integer}
def count_suffix(nums, target)
    return 0 if nums.sort != target.sort
    n = nums.length
    p = 0
    p += 1 while p < n && nums[p] == target[p]
    q = n - 1
    q -= 1 while q > 0 && target[q - 1] >= target[q]
    hi = [p, n - 1].min
    return 0 if q > hi
    hi - q + 1
end

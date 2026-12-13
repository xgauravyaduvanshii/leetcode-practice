# LeetCode 4089. Count Subarrays With Loose Bounds — Medium
# https://leetcode.com/problems/count-subarrays-with-loose-bounds/
# Submission 2209467301 — Accepted, Ruby
#
# My thinking: same idea as the Python version — a loose-bound
# subarray cannot cross an out-of-range element, so the array splits
# into maximal runs of in-range elements. A run of length L contains
# L*(L+1)/2 subarrays; I add that up over the runs.
# @param {Integer[]} nums
# @param {Integer} min_k
# @param {Integer} max_k
# @return {Integer}
def count_subarrays(nums, min_k, max_k)
    total = 0
    run = 0
    nums.each do |x|
        if x >= min_k && x <= max_k
            run += 1
        else
            total += run * (run + 1) / 2
            run = 0
        end
    end
    total += run * (run + 1) / 2
    total
end

# LeetCode 4044. Count Good Cyclic Rotations — Medium
# https://leetcode.com/problems/count-good-cyclic-rotations/
# Submission 2209318060 — Accepted, Ruby
#
# My thinking: a rotation is good when the sum of its first half
# is strictly greater than the sum of its second half, which is
# the same as the first-half sum being more than half of the total.
# I slide a window of length n / 2 over the array: start with the
# sum of the first half, then for each rotation drop the element
# leaving the window and add the element entering it (wrapping
# around with modulo), and count the rotations where twice the
# window sum beats the total.
# @param {Integer[]} nums
# @return {Integer}
def count_good_rotations(nums)
    n = nums.length
    h = n / 2
    total = nums.sum
    first = nums[0, h].sum
    cnt = 0
    n.times do |i|
        cnt += 1 if first * 2 > total
        first -= nums[i]
        first += nums[(i + h) % n]
    end
    cnt
end

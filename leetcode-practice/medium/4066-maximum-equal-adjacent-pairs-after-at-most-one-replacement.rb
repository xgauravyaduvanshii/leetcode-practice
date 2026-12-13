# LeetCode 4066. Maximum Equal Adjacent Pairs After at Most One Replacement — Medium
# https://leetcode.com/problems/maximum-equal-adjacent-pairs-after-at-most-one-replacement/
# Submission 2209433711 — Accepted, Ruby
#
# My thinking: same idea as the Python version — one operation rewrites
# every occurrence of a value x as y, so it turns every adjacent pair
# {x, y} into an equal pair at once while the already-equal pairs stay
# equal. The best choice is the most frequent unordered pair of
# distinct adjacent values; the answer is the already-equal pairs plus
# that frequency (or just the already-equal pairs if there is none).
# @param {Integer[]} nums
# @return {Integer}
def max_equal_adjacent_pairs(nums)
    base = 0
    cnt = Hash.new(0)
    nums.each_cons(2) do |a, b|
        if a == b
            base += 1
        else
            key = a < b ? [a, b] : [b, a]
            cnt[key] += 1
        end
    end
    base + (cnt.values.max || 0)
end

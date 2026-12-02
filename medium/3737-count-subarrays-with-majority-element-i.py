# LeetCode 3737. Count Subarrays With Majority Element I — Medium
# https://leetcode.com/problems/count-subarrays-with-majority-element-i/
# Submission 2208215228 — Accepted, Python3 (1069/1069)
#
# My thinking: NOTE — this Python version uses a different
# algorithm from the Kotlin version (which brute-forces
# O(n^2)): map each element to +1 if it equals target and
# -1 otherwise. A subarray has target as its majority
# exactly when its transformed sum is positive, i.e. when
# its prefix sums satisfy pref[j] > pref[i] for its end
# j and start i. So I walk the array keeping the running
# prefix sum and a sorted list of all earlier prefix sums
# (starting with 0), and for each new prefix sum I add the
# number of earlier prefix sums smaller than it — each one
# starts a majority subarray ending here. O(n^2) time in
# the worst case for the sorted-list inserts, O(n) extra
# space.
import bisect


class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        seen = [0]
        pref = 0
        ans = 0
        for x in nums:
            pref += 1 if x == target else -1
            ans += bisect.bisect_left(seen, pref)
            bisect.insort(seen, pref)
        return ans

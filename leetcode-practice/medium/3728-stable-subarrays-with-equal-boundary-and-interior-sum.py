# LeetCode 3728. Stable Subarrays With Equal Boundary and Interior Sum — Medium
# https://leetcode.com/problems/stable-subarrays-with-equal-boundary-and-interior-sum/
# Submission 2208208574 — Accepted, Python3 (753/753)
#
# My thinking: with prefix sums pref, a subarray [l, r] of
# length at least 3 is stable exactly when capacity[l] =
# capacity[r] and the interior sum pref[r] - pref[l + 1]
# equals that shared boundary value. Rearranged, that is
# capacity[l] = capacity[r] and pref[l + 1] = pref[r] -
# capacity[r]. So I scan r from 2 upward, and before
# counting subarrays ending at r I insert l = r - 2 keyed
# by (capacity[l], pref[l + 1]) into a hash map — l = r - 2
# is the smallest left end giving length 3, and every
# smaller l was inserted on an earlier step. The number of
# stable subarrays ending at r is then just the count stored
# under the key (capacity[r], pref[r] - capacity[r]).
# O(n) time, O(n) extra space.
class Solution:
    def countStableSubarrays(self, capacity: List[int]) -> int:
        n = len(capacity)
        pref = [0] * (n + 1)
        for i, v in enumerate(capacity):
            pref[i + 1] = pref[i] + v
        seen = {}
        ans = 0
        for r in range(2, n):
            l = r - 2
            key = (capacity[l], pref[l + 1])
            seen[key] = seen.get(key, 0) + 1
            ans += seen.get((capacity[r], pref[r] - capacity[r]), 0)
        return ans

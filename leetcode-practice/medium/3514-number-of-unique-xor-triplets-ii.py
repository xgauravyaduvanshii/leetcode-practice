# LeetCode 3514. Number of Unique XOR Triplets II — Medium
# https://leetcode.com/problems/number-of-unique-xor-triplets-ii/
# Submission 2207558808 — Accepted, Python3 (825/825)
#
# My thinking: unlike part I, nums here is an arbitrary array (up to
# 1500 elements, values up to 1500), so the answer has to be computed,
# not counted by a formula. Deduplicate the values first, then build
# the set of all pairwise XORs, then XOR each of those with each
# distinct value once more — the size of that final set is the answer.
# Values are below 2048, so every intermediate XOR is also below 2048
# and the sets stay tiny (at most 2048 entries each), which is why
# the double loop over distinct values is fast enough.
class Solution:
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        vals = list(set(nums))
        pair = {a ^ b for a in vals for b in vals}
        trip = {p ^ c for p in pair for c in vals}
        return len(trip)

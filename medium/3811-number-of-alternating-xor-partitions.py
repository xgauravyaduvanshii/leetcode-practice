# LeetCode 3811. Number of Alternating XOR Partitions — Medium
# https://leetcode.com/problems/number-of-alternating-xor-partitions/
# Submission 2208570112 — Accepted, Python3 (1033/1033)
#
# My thinking: the XOR of a block is the XOR of the prefix xors at its
# two ends, so a block ending at position i works when the prefix xor
# before it equals pref[i] ^ target. I keep two maps: A counts ways to
# reach each prefix xor with the next block needing target1, B the same
# for target2. Walking the array once, the ways to end a target1 block
# at i come from A, and a target2 block from B; then I add those new
# ways into the opposite map at the current prefix, since the next block
# must alternate. The answer is the ways ending at the last position.
class Solution:
    def alternatingXOR(self, nums: List[int], target1: int, target2: int) -> int:
        MOD = 10 ** 9 + 7
        A = {0: 1}
        B = {}
        pref = 0
        dp1 = dp2 = 0
        for x in nums:
            pref ^= x
            dp1 = A.get(pref ^ target1, 0)
            dp2 = B.get(pref ^ target2, 0)
            A[pref] = (A.get(pref, 0) + dp2) % MOD
            B[pref] = (B.get(pref, 0) + dp1) % MOD
        return (dp1 + dp2) % MOD

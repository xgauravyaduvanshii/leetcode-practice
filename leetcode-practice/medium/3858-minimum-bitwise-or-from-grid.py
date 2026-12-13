# LeetCode 3858. Minimum Bitwise OR From Grid — Medium
# https://leetcode.com/problems/minimum-bitwise-or-from-grid/
# Submission 2208776214 — Accepted, Python3 (1007/1007)
#
# My thinking: the answer is a bitwise OR, so I decide its bits from
# the highest down, trying to keep each bit out. A bit can be left out
# exactly when every row still has an element that avoids all the bits
# I have already forbidden plus this bit — then I forbid it and move
# on. If some row has no such element, the bit is unavoidable and I set
# it in the answer. Deciding high bits first is safe because a higher
# bit outweighs every combination of lower bits.
from typing import List


class Solution:
    def minimumOR(self, grid: List[List[int]]) -> int:
        # Bits I have managed to exclude so far; no chosen element
        # may have any of these bits set.
        forbidden = 0
        answer = 0
        # Grid values are at most 10**5 < 2**17, so bits 16 down to 0
        # are all that can ever appear.
        for bit in range(16, -1, -1):
            trial = forbidden | (1 << bit)
            # Can every row still pick an element avoiding trial?
            if all(any((value & trial) == 0 for value in row) for row in grid):
                forbidden = trial
            else:
                answer |= 1 << bit
        return answer

# LeetCode 2105. Watering Plants II — Medium
# https://leetcode.com/problems/watering-plants-ii/
# Submission 2211407434 — Accepted, Python3
#
# My thinking: Alice and Bob walk in from the two ends and
# each refills when their can cannot cover the next plant.
# The middle plant, when both meet, goes to whoever has
# more water left.

from typing import List


class Solution:
    def minimumRefill(self, plants: List[int], capacityA: int, capacityB: int) -> int:
        left, right = 0, len(plants) - 1
        alice = capacityA
        bob = capacityB
        refills = 0
        while left <= right:
            if left == right:
                if alice >= bob:
                    if alice < plants[left]:
                        refills += 1
                else:
                    if bob < plants[left]:
                        refills += 1
            else:
                if alice < plants[left]:
                    alice = capacityA
                    refills += 1
                alice -= plants[left]
                if bob < plants[right]:
                    bob = capacityB
                    refills += 1
                bob -= plants[right]
            left += 1
            right -= 1
        return refills

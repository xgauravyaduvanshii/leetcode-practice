# LeetCode 4045. Count Robot Groups — Medium
# https://leetcode.com/problems/count-robot-groups/
# Submission 2209321338 — Accepted, Python3
#
# My thinking: robots whose consecutive positions differ by at most
# `distance` merge into one group at once, and the merged group takes
# the speed of its rightmost robot — so I scan left to right, starting
# a new group whenever the gap is too big and otherwise overwriting
# the current group's speed with the new rightmost robot's speed.
# After that the groups behave like car fleets moving right: scanning
# from right to left, a group forms its own fleet when its speed is no
# greater than the fleet ahead of it (it never catches up), and
# otherwise it merges into that fleet.
class Solution:
    def countGroups(self, position: list[int], speed: list[int], distance: int) -> int:
        groups = []
        for i, p in enumerate(position):
            if i == 0 or p - position[i - 1] > distance:
                groups.append(speed[i])
            else:
                groups[-1] = speed[i]
        ans = 0
        fleet = None
        for v in reversed(groups):
            if fleet is None or v <= fleet:
                ans += 1
                fleet = v
        return ans

# LeetCode 3694. Distinct Points Reachable After Substring Removal — Medium
# https://leetcode.com/problems/distinct-points-reachable-after-substring-removal/
# Submission 2208171353 — Accepted, Python3 (623/623)
# NOTE: the first attempt, Submission 2208163470, was REJECTED
# with Time Limit Exceeded (it rebuilt the point for every
# window from scratch); this file is the accepted sliding
# window retry, Submission 2208171353.
#
# My thinking: removing a substring only changes the final
# point by the moves that were removed, so I never need to
# replay the remaining string. Let (tx, ty) be the total
# displacement of the whole string — count of R minus count
# of L, and count of U minus count of D, computed with the
# C-speed str.count. For a window s[l:l+k] with displacement
# (wx, wy), removing it leaves the final point at
# (tx - wx, ty - wy). I compute the first window's
# displacement the same way, then slide the window one step
# at a time — dropping s[l] and adding s[l+k] — updating
# (wx, wy) with a small move table, and collect each
# resulting point in a set. The answer is the size of the
# set. O(n) time, O(n) extra space for the set.
class Solution:
    def distinctPoints(self, s: str, k: int) -> int:
        move = {'U': (0, 1), 'D': (0, -1), 'L': (-1, 0), 'R': (1, 0)}
        tx = s.count('R') - s.count('L')
        ty = s.count('U') - s.count('D')
        window = s[:k]
        wx = window.count('R') - window.count('L')
        wy = window.count('U') - window.count('D')
        points = {(tx - wx, ty - wy)}
        for l in range(1, len(s) - k + 1):
            out_dx, out_dy = move[s[l - 1]]
            in_dx, in_dy = move[s[l + k - 1]]
            wx += in_dx - out_dx
            wy += in_dy - out_dy
            points.add((tx - wx, ty - wy))
        return len(points)

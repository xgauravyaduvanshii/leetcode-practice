# LeetCode 2929. Distribute Candies Among Children II — Medium
# https://leetcode.com/problems/distribute-candies-among-children-ii/
# Submission 2206029734 — Accepted, Python3
#
# My thinking: without any limit, three children sharing n candies
# is a stars-and-bars count, C(n+2, 2). Then inclusion-exclusion
# fixes the children who take more than the limit: subtract the
# cases where one child exceeds it, add back where two do, and
# subtract where all three do. C2(m) is 0 whenever m is below 2,
# which keeps the formula safe at the edges.
class Solution:
    def distributeCandies(self, n: int, limit: int) -> int:
        def c2(m):
            return m * (m - 1) // 2 if m >= 2 else 0
        return (
            c2(n + 2)
            - 3 * c2(n - limit + 1)
            + 3 * c2(n - 2 * limit)
            - c2(n - 3 * limit - 1)
        )

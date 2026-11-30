# LeetCode 3096. Minimum Levels to Gain More Points — Medium
# https://leetcode.com/problems/minimum-levels-to-gain-more-points/
# Submission 2206590992 — Accepted, Python3
#
# My thinking: map each level to +1 (possible) or -1 (not), and
# take prefix sums. If Alice plays the first i + 1 levels her
# score is the prefix sum p and Bob's is total - p, so Alice wins
# exactly when 2 * p > total. The first split where that holds is
# the minimum; the last level must stay for Bob, so only splits
# before the end are tried, and -1 when none works.

from itertools import accumulate
from typing import List


class Solution:
    def minimumLevels(self, possible: List[int]) -> int:
        prefix = list(accumulate(1 if x else -1 for x in possible))
        return next(
            (i + 1 for i, p in enumerate(prefix[:-1]) if 2 * p > prefix[-1]),
            -1,
        )

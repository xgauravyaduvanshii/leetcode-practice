# LeetCode 3679. Minimum Discards to Balance Inventory — Medium
# https://leetcode.com/problems/minimum-discards-to-balance-inventory/
# Submission 2208086493 — Accepted, Python3 (543/543)
#
# My thinking: the rule is forced — an arrival must be
# discarded exactly when keeping it would put its type over
# m times among the kept arrivals in the current w-day
# window, and keeping it whenever it is allowed can never
# hurt, because a kept arrival only occupies one of its
# type's m slots and discarding an allowed arrival frees
# nothing for the future. So I walk the arrivals left to
# right, keeping a queue of the kept arrivals (day, type)
# and a count per type inside the window. Before deciding
# about day i I drop the kept arrivals older than day i - w
# + 1 from the queue (only kept arrivals are ever removed,
# discarded ones were never in the window). If the arriving
# type already appears m times among the kept arrivals in
# the window I discard this arrival; otherwise I keep it and
# record it. Every discard is unavoidable and every keep is
# safe, so the greedy count is minimal. O(n) time, O(n)
# extra space.
from collections import Counter, deque


class Solution:
    def minArrivalsToDiscard(self, arrivals: List[int], w: int, m: int) -> int:
        kept = deque()
        counts = Counter()
        discards = 0
        for day, item_type in enumerate(arrivals):
            while kept and kept[0][0] <= day - w:
                _, old_type = kept.popleft()
                counts[old_type] -= 1
            if counts[item_type] >= m:
                discards += 1
            else:
                counts[item_type] += 1
                kept.append((day, item_type))
        return discards

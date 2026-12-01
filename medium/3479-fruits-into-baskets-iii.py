# LeetCode 3479. Fruits Into Baskets III — Medium
# https://leetcode.com/problems/fruits-into-baskets-iii/
# Submission 2207458536 — Accepted, Python3

# My thinking: each fruit needs the leftmost still-free basket whose
# capacity is at least the fruit's quantity, so I need a structure
# that finds that basket and marks it used, fast. A segment tree over
# the baskets storing the maximum remaining capacity in each range
# does both: walk down from the root, always going left when the left
# child's max is big enough, and you land on the leftmost basket that
# fits; then set that leaf to 0 (used) and refresh the maxes on the
# way back up. Each fruit costs O(log n), giving O(n log n) overall.

from typing import List


class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        n = len(baskets)
        size = 1
        while size < n:
            size *= 2
        tree = [0] * (2 * size)
        for i, b in enumerate(baskets):
            tree[size + i] = b
        for i in range(size - 1, 0, -1):
            tree[i] = tree[2 * i] if tree[2 * i] > tree[2 * i + 1] else tree[2 * i + 1]
        unplaced = 0
        for f in fruits:
            if tree[1] < f:
                unplaced += 1
                continue
            # Walk down to the leftmost basket with capacity >= f.
            i = 1
            while i < size:
                i = 2 * i if tree[2 * i] >= f else 2 * i + 1
            tree[i] = 0  # mark the basket used
            i //= 2
            while i:
                tree[i] = tree[2 * i] if tree[2 * i] > tree[2 * i + 1] else tree[2 * i + 1]
                i //= 2
        return unplaced

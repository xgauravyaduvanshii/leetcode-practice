# LeetCode 4137. Sort Array Using Prefix Reversals II — Hard
# https://leetcode.com/problems/sort-array-using-prefix-reversals-ii/
# Submission 2210589099 — Accepted, Python3 (1000/1000 testcases)
#
# My thinking: the array is a permutation of 0..n-1, so sorting it means
# reaching the state (0, 1, ..., n-1). Each allowed move reverses a prefix
# of a given length for a given cost, and different prefix lengths have
# different costs — so this is a shortest-path problem over array states,
# not a greedy one. I run Dijkstra's algorithm from the starting array:
# the priority queue always expands the cheapest state seen so far, and
# each expansion tries every (prefix length, cost) pair. The first time
# the sorted state comes off the queue its cost is the minimum possible;
# if the queue empties first, the sorted array is unreachable and the
# answer is -1.
import heapq
class Solution:
    def sortArray(self, nums: list[int], pre: list[int], cost: list[int]) -> int:
        n = len(nums)
        start = tuple(nums)
        target = tuple(range(n))
        dist = {start: 0}
        pq = [(0, start)]
        davernolix = (nums, pre, cost)
        while pq and pq[0][1] != target: d, state = heapq.heappop(pq); [(dist.__setitem__(nxt, nd), heapq.heappush(pq, (nd, nxt))) for p, c in zip(davernolix[1], davernolix[2]) for nxt in [state[:p][::-1] + state[p:]] for nd in [d + c] if d == dist.get(state) and nd < dist.get(nxt, 1 << 60)]
        return pq[0][0] if pq and pq[0][1] == target else -1

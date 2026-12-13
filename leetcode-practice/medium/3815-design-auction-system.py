# LeetCode 3815. Design Auction System — Medium
# https://leetcode.com/problems/design-auction-system/
# Submission 2208573968 — Accepted, Python3 (509/509)
#
# My thinking: each item keeps a dict of its current bids plus a max
# heap of (bid, user) pairs, so the highest bidder is at the top of
# the heap — ties break toward the higher user id because the heap
# orders by bid first, then by user id. Updates and re-adds just push
# a fresh entry, leaving stale entries behind; when I read the top I
# lazily discard any entry that no longer matches the dict, which
# keeps every operation at heap cost and getHighestBidder correct
# even after updates and removals.
import heapq

class AuctionSystem:

    def __init__(self):
        self.bids = {}
        self.heaps = {}

    def addBid(self, userId: int, itemId: int, bidAmount: int) -> None:
        if itemId not in self.bids:
            self.bids[itemId] = {}
            self.heaps[itemId] = []
        self.bids[itemId][userId] = bidAmount
        heapq.heappush(self.heaps[itemId], (-bidAmount, -userId))

    def updateBid(self, userId: int, itemId: int, newAmount: int) -> None:
        self.bids[itemId][userId] = newAmount
        heapq.heappush(self.heaps[itemId], (-newAmount, -userId))

    def removeBid(self, userId: int, itemId: int) -> None:
        del self.bids[itemId][userId]

    def getHighestBidder(self, itemId: int) -> int:
        if itemId not in self.bids or not self.bids[itemId]:
            return -1
        heap = self.heaps[itemId]
        bids = self.bids[itemId]
        while heap:
            neg_amt, neg_uid = heap[0]
            if bids.get(-neg_uid) == -neg_amt:
                return -neg_uid
            heapq.heappop(heap)
        return -1

# LeetCode 3829. Design Ride Sharing System — Medium
# https://leetcode.com/problems/design-ride-sharing-system/
# Submission 2208589187 — Accepted, Python3 (844/844)
# Rejected attempt: Submission 2208588779 — Wrong Answer (800/844).
#   A sticky-cancel bug: cancelRider before addRider blocked the rider
#   (the cancel was remembered and the later addRider was dropped).
#   Fixed by tracking only riders currently waiting: cancelRider now
#   just discards from the waiting set, and addRider always enqueues.
#
# My thinking: riders and drivers both match in arrival order, so
# each side is a FIFO queue. Cancelling a rider must not disturb the
# queue order, so instead of removing from the middle of the queue I
# keep a set of riders still waiting; matchDriverWithRider lazily
# drops queue heads that are no longer waiting, then pairs the
# earliest waiting rider with the earliest driver. A cancel of an
# already-matched (or never-added) rider is a no-op because the
# waiting set simply does not contain it.
from collections import deque
from typing import List

class RideSharingSystem:

    def __init__(self):
        self.riders = deque()
        self.drivers = deque()
        self.waiting = set()

    def addRider(self, riderId: int) -> None:
        self.riders.append(riderId)
        self.waiting.add(riderId)

    def addDriver(self, driverId: int) -> None:
        self.drivers.append(driverId)

    def matchDriverWithRider(self) -> List[int]:
        while self.riders and self.riders[0] not in self.waiting:
            self.riders.popleft()
        if not self.riders or not self.drivers:
            return [-1, -1]
        rider = self.riders.popleft()
        self.waiting.discard(rider)
        driver = self.drivers.popleft()
        return [driver, rider]

    def cancelRider(self, riderId: int) -> None:
        self.waiting.discard(riderId)

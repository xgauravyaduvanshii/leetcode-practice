# LeetCode 3885. Design Event Manager — Medium
# https://leetcode.com/problems/design-event-manager/
# Submission 2208866067 — Accepted, Python3 (788/788)
#
# My thinking: I keep each event's live priority in a map
# and push every (priority, eventId) pair into a max-heap
# (a min-heap of negative priorities, so the smallest id
# wins a priority tie). An update only changes the map and
# pushes a fresh heap entry — the old entry stays in the
# heap but becomes stale. Polling pops heap tops until one
# is found whose priority still matches the map; that entry
# is the true highest-priority live event, and removing it
# from the map deactivates it. Stale entries are discarded
# for free along the way, so no update ever needs to search
# the heap. Each operation costs O(log n) amortised.
import heapq


class EventManager:

    def __init__(self, events: list[list[int]]):
        self.live = {}
        self.heap = []
        for event_id, priority in events:
            self.live[event_id] = priority
            heapq.heappush(self.heap, (-priority, event_id))

    def updatePriority(self, eventId: int, newPriority: int) -> None:
        if eventId not in self.live:
            return
        self.live[eventId] = newPriority
        heapq.heappush(self.heap, (-newPriority, eventId))

    def pollHighest(self) -> int:
        while self.heap:
            neg_priority, event_id = self.heap[0]
            if self.live.get(event_id) == -neg_priority:
                heapq.heappop(self.heap)
                del self.live[event_id]
                return event_id
            heapq.heappop(self.heap)
        return -1


# Your EventManager object will be instantiated and called as such:
# obj = EventManager(events)
# obj.updatePriority(eventId,newPriority)
# param_2 = obj.pollHighest()

# LeetCode 4025. Minimize the Maximum Waiting Time at Synchronized Traffic Lights — Medium
# https://leetcode.com/problems/minimize-the-maximum-waiting-time-at-synchronized-traffic-lights/
# Submission 2209296544 — Accepted, Python3
#
# My thinking: every car may be assigned to any light, so the best
# light for a car is the one with the longest green phase, max(lights).
# A car arriving at time t is at residue r = t % period inside its
# cycle: it waits 0 if r is still inside the green phase (r < max
# green), otherwise it waits until the next cycle starts, period - r.
# The penalty of an assignment is the worst wait over all cars, and
# since each car can independently use the longest-green light, the
# minimum penalty is just that worst wait.
class Solution:
    def minPenalty(self, period: int, lights: list[int], arrivalTime: list[int]) -> int:
        max_green = max(lights)
        return max((period - t % period if t % period >= max_green else 0 for t in arrivalTime), default=0)

# LeetCode 4080. Design Bus Seat Booking System — Medium
# https://leetcode.com/problems/design-bus-seat-booking-system/
# Submission 2209454535 — Accepted, Python3
#
# My thinking: a middle seat always costs 1. A window seat costs 3
# only if its adjacent middle seat is already booked when it is
# booked, else 1 — so I record each booked seat's cost at booking
# time and keep the running total; freeing a seat subtracts the cost
# it was booked at. For the minimum, booking every window seat before
# its adjacent middle seat makes every seat cost 1, so the smallest
# possible total is just the number of booked seats.
class BusBooking:

    def __init__(self, n: int):
        self.booked = {}
        self.total = 0

    def toggle(self, seat: str) -> None:
        if seat in self.booked:
            self.total -= self.booked.pop(seat)
            return
        letter = seat[0]
        row = seat[1:]
        if letter == 'B' or letter == 'C':
            cost = 1
        else:
            adj = ('B' if letter == 'A' else 'C') + row
            cost = 3 if adj in self.booked else 1
        self.booked[seat] = cost
        self.total += cost

    def getTotalTime(self) -> int:
        return self.total

    def getMinTime(self) -> int:
        return len(self.booked)

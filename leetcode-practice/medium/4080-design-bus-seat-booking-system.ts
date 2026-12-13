// LeetCode 4080. Design Bus Seat Booking System — Medium
// https://leetcode.com/problems/design-bus-seat-booking-system/
// Submission 2209456364 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — a middle seat always
// costs 1; a window seat costs 3 only if its adjacent middle seat is
// already booked when it is booked, else 1. I record each booked
// seat's cost at booking time and keep the running total; freeing a
// seat subtracts the cost it was booked at. For the minimum, booking
// every window seat before its adjacent middle seat makes every seat
// cost 1, so the smallest possible total is just the number of booked
// seats.
class BusBooking {
    private booked: Map<string, number>;
    private total: number;

    constructor(n: number) {
        this.booked = new Map();
        this.total = 0;
    }

    toggle(seat: string): void {
        if (this.booked.has(seat)) {
            this.total -= this.booked.get(seat)!;
            this.booked.delete(seat);
            return;
        }
        const letter = seat[0];
        const row = seat.slice(1);
        let cost: number;
        if (letter === 'B' || letter === 'C') {
            cost = 1;
        } else {
            const adj = (letter === 'A' ? 'B' : 'C') + row;
            cost = this.booked.has(adj) ? 3 : 1;
        }
        this.booked.set(seat, cost);
        this.total += cost;
    }

    getTotalTime(): number {
        return this.total;
    }

    getMinTime(): number {
        return this.booked.size;
    }
}

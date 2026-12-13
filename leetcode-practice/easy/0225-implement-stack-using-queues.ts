// LeetCode 225. Implement Stack using Queues — Easy
// https://leetcode.com/problems/implement-stack-using-queues/
// Submission 2213335406 — Accepted, TypeScript

// My thinking: Keep one queue and, on every push, rotate the older
// elements behind the new one so the newest element is always at the
// front, ready to pop.
class MyStack {
    private queue: number[] = [];

    constructor() {
    }

    push(x: number): void {
        this.queue.push(x);
        for (let i = 0; i < this.queue.length - 1; i++) {
            this.queue.push(this.queue.shift()!);
        }
    }

    pop(): number {
        return this.queue.shift()!;
    }

    top(): number {
        return this.queue[0];
    }

    empty(): boolean {
        return this.queue.length === 0;
    }
}

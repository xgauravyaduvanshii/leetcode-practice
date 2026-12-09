// LeetCode 232. Implement Queue using Stacks — Easy
// https://leetcode.com/problems/implement-queue-using-stacks/
// Submission 2213345654 — Accepted, TypeScript

// My thinking: Push onto the input stack and lazily move everything to
// the output stack only when it is empty, so the oldest element is always
// on top for popping and peeking.
class MyQueue {
    private inStack: number[] = [];
    private outStack: number[] = [];

    constructor() {
    }

    push(x: number): void {
        this.inStack.push(x);
    }

    pop(): number {
        this.moveToOut();
        return this.outStack.pop()!;
    }

    peek(): number {
        this.moveToOut();
        return this.outStack[this.outStack.length - 1];
    }

    empty(): boolean {
        return this.inStack.length === 0 && this.outStack.length === 0;
    }

    private moveToOut(): void {
        if (this.outStack.length === 0) {
            while (this.inStack.length > 0) {
                this.outStack.push(this.inStack.pop()!);
            }
        }
    }
}

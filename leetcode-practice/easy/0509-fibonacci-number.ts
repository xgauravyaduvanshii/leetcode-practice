// LeetCode 509. Fibonacci Number — Easy
// https://leetcode.com/problems/fibonacci-number/
// Submission 2213551621 — Accepted, TypeScript

// My thinking: I only need the last two numbers. I start with 0 and 1,
// and step forward n times — each step the new number is the sum of the
// two before it.
function fib(n: number): number {
    let a = 0;
    let b = 1;
    for (let i = 0; i < n; i++) {
        const next = a + b;
        a = b;
        b = next;
    }
    return a;
}

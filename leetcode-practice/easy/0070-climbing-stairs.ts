// LeetCode 70. Climbing Stairs — Easy
// https://leetcode.com/problems/climbing-stairs/
// Submission 2213270617 — Accepted, TypeScript

// My thinking: The ways to reach step n are the ways to n - 1 plus the
// ways to n - 2, so it is Fibonacci from 1, 2.
function climbStairs(n: number): number {
    if (n <= 2) {
        return n;
    }
    let prev = 1;
    let curr = 2;
    for (let i = 3; i <= n; i++) {
        const next = prev + curr;
        prev = curr;
        curr = next;
    }
    return curr;
}

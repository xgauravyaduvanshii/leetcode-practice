// LeetCode 412. Fizz Buzz — Easy
// https://leetcode.com/problems/fizz-buzz/
// Submission 2213410803 — Accepted, TypeScript

// My thinking: For each number from 1 to n, output FizzBuzz when divisible
// by both 3 and 5, Fizz or Buzz for one of them, and the number itself
// otherwise.
function fizzBuzz(n: number): string[] {
    const result: string[] = [];
    for (let i = 1; i <= n; i++) {
        if (i % 15 === 0) {
            result.push("FizzBuzz");
        } else if (i % 3 === 0) {
            result.push("Fizz");
        } else if (i % 5 === 0) {
            result.push("Buzz");
        } else {
            result.push(String(i));
        }
    }
    return result;
}

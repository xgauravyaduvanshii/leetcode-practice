// LeetCode 504. Base 7 — Easy
// https://leetcode.com/problems/base-7/
// Submission 2213549835 — Accepted, TypeScript

// My thinking: Same as converting to any base — keep taking the remainder
// when divided by 7 and divide down. I remember the sign first, work with
// the positive number, and put the minus back at the end.
function convertToBase7(num: number): string {
    if (num === 0) {
        return "0";
    }
    const negative = num < 0;
    let n = Math.abs(num);
    const digits: string[] = [];
    while (n > 0) {
        digits.push(String(n % 7));
        n = Math.floor(n / 7);
    }
    const result = digits.reverse().join("");
    return negative ? "-" + result : result;
}

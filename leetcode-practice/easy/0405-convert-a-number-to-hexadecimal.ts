// LeetCode 405. Convert a Number to Hexadecimal — Easy
// https://leetcode.com/problems/convert-a-number-to-hexadecimal/
// Submission 2213404852 — Accepted, TypeScript

// My thinking: Convert the number to its unsigned 32-bit form so
// negatives wrap correctly, then repeatedly take the lowest four bits as
// a hex digit.
function toHex(num: number): string {
    if (num === 0) {
        return "0";
    }
    const digits = "0123456789abcdef";
    let n = num >>> 0;
    let result = "";
    while (n > 0) {
        result = digits[n & 15] + result;
        n >>>= 4;
    }
    return result;
}

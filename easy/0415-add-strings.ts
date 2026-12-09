// LeetCode 415. Add Strings — Easy
// https://leetcode.com/problems/add-strings/
// Submission 2213414578 — Accepted, TypeScript

// My thinking: Add the two numbers digit by digit from the right,
// carrying tens forward, and prepend any leftover carry at the end.
function addStrings(num1: string, num2: string): string {
    let i = num1.length - 1;
    let j = num2.length - 1;
    let carry = 0;
    let result = "";
    while (i >= 0 || j >= 0 || carry > 0) {
        const d1 = i >= 0 ? num1.charCodeAt(i) - 48 : 0;
        const d2 = j >= 0 ? num2.charCodeAt(j) - 48 : 0;
        const sum = d1 + d2 + carry;
        result = String(sum % 10) + result;
        carry = Math.floor(sum / 10);
        i--;
        j--;
    }
    return result;
}

// LeetCode 67. Add Binary — Easy
// https://leetcode.com/problems/add-binary/
// Submission 2213267880 — Accepted, TypeScript

// My thinking: Add from the rightmost bits with a carry, exactly like
// adding decimal numbers by hand.
function addBinary(a: string, b: string): string {
    let i = a.length - 1;
    let j = b.length - 1;
    let carry = 0;
    let result = "";
    while (i >= 0 || j >= 0 || carry > 0) {
        let sum = carry;
        if (i >= 0) {
            sum += a[i].charCodeAt(0) - 48;
            i--;
        }
        if (j >= 0) {
            sum += b[j].charCodeAt(0) - 48;
            j--;
        }
        result = (sum % 2) + result;
        carry = Math.floor(sum / 2);
    }
    return result;
}

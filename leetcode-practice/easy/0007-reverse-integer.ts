// LeetCode 7. Reverse Integer — Easy
// https://leetcode.com/problems/reverse-integer/
// Submission 2213241871 — Accepted, TypeScript

// My thinking: I pull the digits off one by one from the right and build
// the reversed number, but I check for 32-bit overflow BEFORE each
// multiply (LeetCode rejects the value growing past the limit even
// briefly), returning 0 when the result would not fit.
function reverse(x: number): number {
    let rev = 0;
    let n = x;
    while (n !== 0) {
        const digit = n % 10;
        if (rev > 214748364 || (rev === 214748364 && digit > 7)) return 0;
        if (rev < -214748364 || (rev === -214748364 && digit < -8)) return 0;
        rev = rev * 10 + digit;
        n = Math.trunc(n / 10);
    }
    return rev;
}

// LeetCode 258. Add Digits — Easy
// https://leetcode.com/problems/add-digits/
// Submission 2213355886 — Accepted, TypeScript

// My thinking: Repeatedly add the digits of the number until only one
// digit remains, which is the digital root.
function addDigits(num: number): number {
    while (num >= 10) {
        let sum = 0;
        while (num > 0) {
            sum += num % 10;
            num = Math.floor(num / 10);
        }
        num = sum;
    }
    return num;
}

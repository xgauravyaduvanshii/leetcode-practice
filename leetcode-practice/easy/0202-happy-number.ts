// LeetCode 202. Happy Number — Easy
// https://leetcode.com/problems/happy-number/
// Submission 2213322408 — Accepted, TypeScript

// My thinking: Repeatedly replace the number by the sum of the squares of
// its digits, stopping when it reaches 1 or repeats a value already seen.
function isHappy(n: number): boolean {
    const seen = new Set<number>();
    while (n !== 1 && !seen.has(n)) {
        seen.add(n);
        let sum = 0;
        while (n > 0) {
            const digit = n % 10;
            sum += digit * digit;
            n = Math.floor(n / 10);
        }
        n = sum;
    }
    return n === 1;
}

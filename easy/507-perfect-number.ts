// LeetCode 507. Perfect Number — Easy
// https://leetcode.com/problems/perfect-number/
// Submission 2213550731 — Accepted, TypeScript

// My thinking: A perfect number equals the sum of its proper divisors.
// Divisors come in pairs, so I only need to check up to the square root
// and add both members of each pair I find.
function checkPerfectNumber(num: number): boolean {
    if (num <= 1) {
        return false;
    }
    let total = 1;
    let i = 2;
    while (i * i <= num) {
        if (num % i === 0) {
            total += i;
            if (i * i !== num) {
                total += num / i;
            }
        }
        i++;
    }
    return total === num;
}

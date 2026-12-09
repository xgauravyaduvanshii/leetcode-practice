// LeetCode 441. Arranging Coins — Easy
// https://leetcode.com/problems/arranging-coins/
// Submission 2213418896 — Accepted, TypeScript

// My thinking: Binary search the largest k such that the first k rows
// need k times k plus 1 over 2 coins, which must not exceed n.
function arrangeCoins(n: number): number {
    let left = 0;
    let right = n;
    while (left <= right) {
        const mid = Math.floor((left + right) / 2);
        const needed = (mid * (mid + 1)) / 2;
        if (needed === n) {
            return mid;
        } else if (needed < n) {
            left = mid + 1;
        } else {
            right = mid - 1;
        }
    }
    return right;
}

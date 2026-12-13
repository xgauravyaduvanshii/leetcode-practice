// LeetCode 3007. Maximum Number That Sum of the Prices Is Less Than or Equal to K — Medium
// https://leetcode.com/problems/maximum-number-that-sum-of-the-prices-is-less-than-or-equal-to-k/
// Submission 2206301771 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — the price of a
// number counts its set bits at positions that are multiples of x,
// and the total price up to n can be counted in closed form: for
// each such bit position p, the bit is set in half of every 2^p
// cycle, plus a partial cycle at the end. That total only grows
// with n, so I build the biggest affordable number greedily from
// the top bit down, keeping each bit only while the total price
// stays within k.
function acc(n: number, x: number): number {
    let total = 0;
    for (let p = x; p <= 60; p += x) { const cycle = Math.pow(2, p); const half = Math.pow(2, p - 1); total += Math.floor((n + 1) / cycle) * half + Math.max(0, (n + 1) % cycle - half); }
    return total;
}
function findMaximumNumber(k: number, x: number): number {
    let ans = 0;
    for (let bit = 60; bit >= 0; bit--) { const cand = ans + Math.pow(2, bit); if (acc(cand, x) <= k) { ans = cand; } }
    return ans;
}

// LeetCode 4058. Maximum Pulse Value After One Subarray Rotation — Medium
// https://leetcode.com/problems/maximum-pulse-value-after-one-subarray-rotation/
// Submission 2209422565 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — keep the alternating
// prefix sums P, scan the right end r of the rotated subarray, and
// keep the best prefix P[l] / P[l+1] per parity seen so far. The best
// gain from any rotation ending at r is twice the difference between
// one of those best prefixes and P[r+1]; the answer is the original
// pulse P[n] plus the largest positive gain (or 0, doing nothing).
function maxValue(nums: number[]): number {
    const n = nums.length;
    const P: number[] = new Array(n + 1).fill(0);
    for (let i = 0; i < n; i++) {
        P[i + 1] = P[i] + (i % 2 === 0 ? nums[i] : -nums[i]);
    }
    let best = 0;
    const maxPl: number[] = [-Infinity, -Infinity];
    const maxPl1: number[] = [-Infinity, -Infinity];
    for (let r = 1; r < n; r++) {
        const l = r - 1;
        const p = l & 1;
        if (P[l] > maxPl[p]) maxPl[p] = P[l];
        if (P[l + 1] > maxPl1[p]) maxPl1[p] = P[l + 1];
        const pr = r & 1;
        let gain = 2 * (maxPl1[pr] - P[r + 1]);
        const gain2 = 2 * (maxPl[1 - pr] - P[r + 1]);
        if (gain2 > gain) gain = gain2;
        if (gain > best) best = gain;
    }
    return P[n] + best;
};

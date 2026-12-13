// LeetCode 3164. Find the Number of Good Pairs II — Medium
// https://leetcode.com/problems/find-the-number-of-good-pairs-ii/
// Submission 2206746188 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — a pair is good
// when a is divisible by b * k, so count the frequencies of
// v = y * k from nums2 and of each a in nums1, then for each v
// add up the nums1 frequencies at its multiples.

function numberOfPairs(nums1: number[], nums2: number[], k: number): number {
    let maxA = 0;
    for (const a of nums1) if (a > maxA) maxA = a;
    const freq1 = new Array<number>(maxA + 1).fill(0);
    for (const a of nums1) freq1[a]++;
    const freq2 = new Map<number, number>();
    for (const y of nums2) {
        const v = y * k;
        if (v <= maxA) freq2.set(v, (freq2.get(v) ?? 0) + 1);
    }
    let ans = 0;
    for (const [v, c] of freq2) {
        let s = 0;
        for (let m = v; m <= maxA; m += v) s += freq1[m];
        ans += c * s;
    }
    return ans;
};

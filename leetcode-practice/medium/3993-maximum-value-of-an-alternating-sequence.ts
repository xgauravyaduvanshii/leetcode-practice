// LeetCode 3993. Maximum Value of an Alternating Sequence — Medium
// https://leetcode.com/problems/maximum-value-of-an-alternating-sequence/
// Submission 2209160731 — Accepted, TypeScript
//
// My thinking: the sequence must alternate up and down by 1 or m,
// starting from s, so I can choose whether the first step goes up
// or down. Starting with an increase: the first peak is s + m, and
// each further peak gains m - 1 (drop 1 to a valley, then rise m).
// Starting with a decrease the peaks are one lower each time, so
// the increase-first pattern always wins. With n terms there are
// n // 2 peaks after the first one, and the last peak is the
// maximum value in the sequence.
function maximumValue(n: number, s: number, m: number): number {
    if (n === 1) {
        return s;
    }
    // Start with an increase: first peak is s + m, then each further peak
    // gains m - 1 (drop 1 to a valley, then rise m). This beats the
    // decrease-first pattern, whose peaks are one lower each time.
    return s + m + (Math.floor(n / 2) - 1) * (m - 1);
}

// LeetCode 485. Max Consecutive Ones — Easy
// https://leetcode.com/problems/max-consecutive-ones/
// Submission 2213433743 — Accepted, TypeScript

// My thinking: Scan once, growing the current run of ones and remembering
// the longest run seen, resetting the run whenever a zero appears.
function findMaxConsecutiveOnes(nums: number[]): number {
    let best = 0;
    let current = 0;
    for (const n of nums) {
        if (n === 1) {
            current++;
            best = Math.max(best, current);
        } else {
            current = 0;
        }
    }
    return best;
}

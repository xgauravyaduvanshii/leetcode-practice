// LeetCode 495. Teemo Attacking — Easy
// https://leetcode.com/problems/teemo-attacking/
// Submission 2213435406 — Accepted, TypeScript

// My thinking: Each attack poisons for the full duration unless the next
// attack lands sooner, in which case only the gap until that next attack
// counts, plus the full duration for the last attack.
function findPoisonedDuration(timeSeries: number[], duration: number): number {
    let total = 0;
    for (let i = 0; i < timeSeries.length - 1; i++) {
        total += Math.min(duration, timeSeries[i + 1] - timeSeries[i]);
    }
    return total + duration;
}

// LeetCode 414. Third Maximum Number — Easy
// https://leetcode.com/problems/third-maximum-number/
// Submission 2213412444 — Accepted, TypeScript

// My thinking: Track the three largest distinct values seen so far,
// updating them as each new distinct number arrives, and fall back to the
// largest if fewer than three distinct values exist.
function thirdMax(nums: number[]): number {
    let first: number | null = null;
    let second: number | null = null;
    let third: number | null = null;
    for (const n of nums) {
        if (n === first || n === second || n === third) {
            continue;
        }
        if (first === null || n > first) {
            third = second;
            second = first;
            first = n;
        } else if (second === null || n > second) {
            third = second;
            second = n;
        } else if (third === null || n > third) {
            third = n;
        }
    }
    return third === null ? first! : third;
}

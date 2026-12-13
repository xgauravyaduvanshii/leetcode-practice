// LeetCode 3927. Minimize Array Sum Using Divisible Replacements — Medium
// https://leetcode.com/problems/minimize-array-sum-using-divisible-replacements/
// Submission 2208907326 — Accepted, TypeScript (1002/1002 testcases)
//
// My thinking: same idea as the Python version — replacing an
// element by one of its divisors can be repeated, so every element
// can shrink all the way down to the smallest value in the array
// that divides it. I sort the distinct values ascending and, for
// each one in turn, hand it to every multiple of it that has not
// been claimed yet; going in ascending order means the first
// divisor to claim a value is its smallest divisor. Adding up each
// element's smallest divisor gives the minimum possible sum.
function minArraySum(nums: number[]): number {
    const present = new Set(nums);
    const smallest = new Map<number, number>();
    const top = Math.max(...nums);
    for (const d of [...present].sort((a, b) => a - b)) {
        for (let m = d; m <= top; m += d) {
            if (present.has(m) && !smallest.has(m)) smallest.set(m, d);
        }
    }
    let total = 0;
    for (const v of nums) total += smallest.get(v)!;
    return total;
}

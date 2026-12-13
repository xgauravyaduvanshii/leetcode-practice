// LeetCode 3397. Maximum Number of Distinct Elements After Operations — Medium
// https://leetcode.com/problems/maximum-number-of-distinct-elements-after-operations/
// Submission 2207295982 — Accepted, TypeScript
//
// My thinking: I sort the numbers and hand out the smallest free value I
// can to each one in turn. For x I can use anything from x-k to x+k, and
// to leave room for the later (larger) numbers I take the smallest value
// in that range that is not already taken — max(x-k, previous+1). If that
// is still within x+k I take it and count one more distinct value;
// otherwise x has to collide with an earlier value. Taking the smallest
// free value can never hurt: any solution can be shifted to use it without
// losing a distinct value.

function maxDistinctElements(nums: number[], k: number): number {
    nums.sort((a, b) => a - b);
    let count = 0;
    let prev: number | null = null; // last value used
    for (const x of nums) {
        const cand = prev === null ? x - k : Math.max(x - k, prev + 1);
        if (cand <= x + k) {
            count++;
            prev = cand;
        }
    }
    return count;
}

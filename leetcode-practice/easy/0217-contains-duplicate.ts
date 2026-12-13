// LeetCode 217. Contains Duplicate — Easy
// https://leetcode.com/problems/contains-duplicate/
// Submission 2213330326 — Accepted, TypeScript

// My thinking: Remember every number seen so far in a set and return true
// the moment a number repeats.
function containsDuplicate(nums: number[]): boolean {
    const seen = new Set<number>();
    for (const num of nums) {
        if (seen.has(num)) {
            return true;
        }
        seen.add(num);
    }
    return false;
}

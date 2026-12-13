// LeetCode 350. Intersection of Two Arrays II — Easy
// https://leetcode.com/problems/intersection-of-two-arrays-ii/
// Submission 2213387946 — Accepted, TypeScript

// My thinking: Count how many times each number appears in the first
// array, then walk the second array taking a number only while its
// remaining count is positive.
function intersect(nums1: number[], nums2: number[]): number[] {
    const counts = new Map<number, number>();
    for (const n of nums1) {
        counts.set(n, (counts.get(n) ?? 0) + 1);
    }
    const result: number[] = [];
    for (const n of nums2) {
        const c = counts.get(n) ?? 0;
        if (c > 0) {
            result.push(n);
            counts.set(n, c - 1);
        }
    }
    return result;
}

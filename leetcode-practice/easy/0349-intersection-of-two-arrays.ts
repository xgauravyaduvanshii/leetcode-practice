// LeetCode 349. Intersection of Two Arrays — Easy
// https://leetcode.com/problems/intersection-of-two-arrays/
// Submission 2213384555 — Accepted, TypeScript

// My thinking: Put the first array's numbers in a set, then collect each
// number of the second array that appears in it, deduplicating the result.
function intersection(nums1: number[], nums2: number[]): number[] {
    const set1 = new Set(nums1);
    const result = new Set<number>();
    for (const num of nums2) {
        if (set1.has(num)) {
            result.add(num);
        }
    }
    return [...result];
}

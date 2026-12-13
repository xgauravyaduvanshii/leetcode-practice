// LeetCode 2934. Minimum Operations to Maximize Last Elements in Arrays — Medium
// https://leetcode.com/problems/minimum-operations-to-maximize-last-elements-in-arrays/
// Submission 2206041123 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — the last pair can
// stay or be swapped, and then every earlier pair is forced: leave
// it if it fits, swap it if only the swapped way fits, and give up
// if neither fits. Try both choices for the last pair and keep the
// cheaper working one.
function minOperations(nums1: number[], nums2: number[]): number {
    const n = nums1.length;
    const INF = Infinity;
    const check = (last1: number, last2: number, base: number): number => {
        let ops = base;
        for (let i = 0; i < n - 1; i++) {
            const x = nums1[i], y = nums2[i];
            if (x <= last1 && y <= last2) continue;
            if (y <= last1 && x <= last2) ops++;
            else return INF;
        }
        return ops;
    };
    const ans = Math.min(
        check(nums1[n - 1], nums2[n - 1], 0),
        check(nums2[n - 1], nums1[n - 1], 1)
    );
    return ans === INF ? -1 : ans;
};

// LeetCode 278. First Bad Version — Easy
// https://leetcode.com/problems/first-bad-version/
// Submission 2213363720 — Accepted, TypeScript

// My thinking: Binary-search the version range, moving left whenever the
// middle version is bad and right otherwise, until the first bad version
// is pinned down. Filed exactly as submitted: the template uses a `var
// solution` assignment with the Relation API comment, not a function
// declaration.
/**
 * The knows API is defined in the parent class Relation.
 * isBadVersion(version: number): boolean {
 *     ...
 * };
 */
var solution = function(isBadVersion: any) {

    return function(n: number): number {
        let left = 1;
        let right = n;
        while (left < right) {
            const mid = Math.floor(left + (right - left) / 2);
            if (isBadVersion(mid)) {
                right = mid;
            } else {
                left = mid + 1;
            }
        }
        return left;
    };
};

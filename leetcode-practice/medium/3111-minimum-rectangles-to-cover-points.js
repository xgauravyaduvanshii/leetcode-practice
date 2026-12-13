// LeetCode 3111. Minimum Rectangles to Cover Points — Medium
// https://leetcode.com/problems/minimum-rectangles-to-cover-points/
// Submission 2206701073 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — only the
// x-coordinates matter, so sort them and greedily cover from the
// leftmost uncovered point with a rectangle reaching x + w; that
// covers as far right as any rectangle starting there can.

/**
 * @param {number[][]} points
 * @param {number} w
 * @return {number}
 */
var minRectanglesToCoverPoints = function(points, w) {
    const xs = points.map(p => p[0]).sort((a, b) => a - b);
    let ans = 0;
    let i = 0;
    const n = xs.length;
    while (i < n) {
        ans++;
        const limit = xs[i] + w;
        i++;
        while (i < n && xs[i] <= limit) {
            i++;
        }
    }
    return ans;
};

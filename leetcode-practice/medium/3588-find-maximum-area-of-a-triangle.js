// LeetCode 3588. Find Maximum Area of a Triangle — Medium
// https://leetcode.com/problems/find-maximum-area-of-a-triangle/
// Submission 2207846351 — Accepted, JavaScript (906/906)
//
// My thinking: same idea as the Python version — a valid triangle
// needs a side parallel to an axis, so its base is either
// horizontal (two points sharing a y) or vertical (two points
// sharing an x). For a horizontal base at height y, the longest
// base in that row is max x - min x, and the tallest third point
// is the point farthest from that row, one of the global y
// extremes, so the height is max(y - minY, maxY - y). The same
// holds with x and y swapped for vertical bases. I group points
// by y and by x, and for each group take base * height; twice
// the area is base * height, and the answer is the largest of
// those, or -1 when every group has zero base.
/**
 * @param {number[][]} coords
 * @return {number}
 */
var maxArea = function(coords) {
    let minX = Infinity, maxX = -Infinity;
    let minY = Infinity, maxY = -Infinity;
    const byY = new Map();  // y -> x's of points on that row
    const byX = new Map();  // x -> y's of points on that column
    for (const [x, y] of coords) {
        if (x < minX) minX = x;
        if (x > maxX) maxX = x;
        if (y < minY) minY = y;
        if (y > maxY) maxY = y;
        if (!byY.has(y)) byY.set(y, []);
        byY.get(y).push(x);
        if (!byX.has(x)) byX.set(x, []);
        byX.get(x).push(y);
    }
    let best = 0;
    for (const [y, xs] of byY) {
        const base = Math.max(...xs) - Math.min(...xs);
        if (base > 0) {
            const height = Math.max(y - minY, maxY - y);
            best = Math.max(best, base * height);
        }
    }
    for (const [x, ys] of byX) {
        const base = Math.max(...ys) - Math.min(...ys);
        if (base > 0) {
            const height = Math.max(x - minX, maxX - x);
            best = Math.max(best, base * height);
        }
    }
    return best === 0 ? -1 : best;
};

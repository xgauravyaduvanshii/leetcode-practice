// LeetCode 3001. Minimum Moves to Capture The Queen — Medium
// https://leetcode.com/problems/minimum-moves-to-capture-the-queen/
// Submission 2206286704 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — the answer is 1
// or 2. The rook takes in one move when it shares the queen's row
// or column and the bishop is not standing between them. The bishop
// takes in one move when it shares a diagonal with the queen and
// the rook is not standing between them on that diagonal. Otherwise
// one preparatory move always suffices, so the answer is 2.
var minMovesToCaptureTheQueen = function(a, b, c, d, e, f) {
    const rook = (a === e && !(c === a && Math.min(b, f) < d && d < Math.max(b, f))) || (b === f && !(d === b && Math.min(a, e) < c && c < Math.max(a, e)));
    const bishop = Math.abs(c - e) === Math.abs(d - f) && !(Math.min(c, e) <= a && a <= Math.max(c, e) && Math.min(d, f) <= b && b <= Math.max(d, f) && Math.abs(a - e) === Math.abs(b - f));
    return (rook || bishop) ? 1 : 2;
};

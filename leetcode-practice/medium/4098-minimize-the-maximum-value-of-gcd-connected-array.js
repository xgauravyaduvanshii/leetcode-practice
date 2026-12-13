// LeetCode 4098. Minimize the Maximum Value of GCD-Connected Array — Medium
// https://leetcode.com/problems/minimize-the-maximum-value-of-gcd-connected-array/
// Submission 2209478699 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — let p be the
// smallest prime factor of value. Going left from value, the largest
// number sharing a factor with value is value - p, and every step
// left must drop by at least 2 (neighbours sharing a factor differ
// by at least 2); the numbers value-p, value-p-2, ... are all even,
// so they work, and they stay positive exactly when
// value - p >= 2*index. Going right, the smallest number above
// value sharing a factor is value + p, then +2 at each step (all
// even, so consecutive gcds are at least 2). With t numbers to the
// right of value, the last is value + p + 2*(t-1); if there is no
// number to the right, the answer is value itself. value = 1 can
// never work.
/**
 * @param {number} n
 * @param {number} index
 * @param {number} value
 * @return {number}
 */
var minimumMaxValue = function(n, index, value) {
    if (value === 1) return -1;
    let p = value;
    for (let d = 2; d * d <= value; d += (d === 2 ? 1 : 2)) {
        if (value % d === 0) { p = d; break; }
    }
    if (value - p < 2 * index) return -1;
    const t = n - index - 1;
    if (t === 0) return value;
    return value + p + 2 * (t - 1);
};

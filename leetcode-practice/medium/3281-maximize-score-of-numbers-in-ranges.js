// LeetCode 3281. Maximize Score of Numbers in Ranges — Medium
// https://leetcode.com/problems/maximize-score-of-numbers-in-ranges/
// Submission 2206973047 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — the score is monotone,
// so I binary-search the largest feasible gap and place greedily: each
// number goes to the earliest spot allowed, the larger of its interval
// start and the previous pick plus the gap; past the interval end means
// the gap is too big.

/**
 * @param {number[]} start
 * @param {number} d
 * @return {number}
 */
var maxPossibleScore = function(start, d) {
    start.sort((a, b) => a - b);
    function feasible(s) {
        let prev = start[0];
        for (let i = 1; i < start.length; i++) {
            const cur = Math.max(start[i], prev + s);
            if (cur > start[i] + d) return false;
            prev = cur;
        }
        return true;
    }
    let lo = 0, hi = 2000000001;
    while (lo + 1 < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (feasible(mid)) lo = mid;
        else hi = mid;
    }
    return lo;
};

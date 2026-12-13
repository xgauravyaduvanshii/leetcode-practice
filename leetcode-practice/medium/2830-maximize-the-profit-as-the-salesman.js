// LeetCode 2830. Maximize the Profit as the Salesman — Medium
// https://leetcode.com/problems/maximize-the-profit-as-the-salesman/
// Submission 2205338263 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — weighted
// interval scheduling: sort by end day, and for each offer
// take the max of skipping it or taking it plus the best
// profit from offers ending before its start day.
/**
 * @param {number} n
 * @param {number[][]} offers
 * @return {number}
 */
var maximizeTheProfit = function(n, offers) {
    offers.sort((a, b) => a[1] - b[1]);
    const ends = offers.map(o => o[1]);
    const dp = new Array(offers.length + 1).fill(0);
    for (let i = 0; i < offers.length; i++) {
        const [s, e, g] = offers[i];
        let lo = 0, hi = ends.length;
        while (lo < hi) {
            const mid = (lo + hi) >> 1;
            if (ends[mid] < s) lo = mid + 1;
            else hi = mid;
        }
        dp[i + 1] = Math.max(dp[i], dp[lo] + g);
    }
    return dp[offers.length];
};

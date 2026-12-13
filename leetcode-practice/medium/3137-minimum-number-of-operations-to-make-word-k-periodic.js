// LeetCode 3137. Minimum Number of Operations to Make Word K-Periodic — Medium
// https://leetcode.com/problems/minimum-number-of-operations-to-make-word-k-periodic/
// Submission 2206725084 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — split into
// blocks of length k, keep the most frequent block, and change
// the rest; the answer is blocks minus the largest frequency.

/**
 * @param {string} word
 * @param {number} k
 * @return {number}
 */
var minimumOperationsToMakeKPeriodic = function(word, k) {
    const freq = new Map();
    let total = 0;
    for (let i = 0; i < word.length; i += k) {
        const block = word.slice(i, i + k);
        freq.set(block, (freq.get(block) || 0) + 1);
        total++;
    }
    let best = 0;
    for (const v of freq.values()) {
        best = Math.max(best, v);
    }
    return total - best;
};

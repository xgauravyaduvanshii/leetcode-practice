// LeetCode 3922. Minimum Flips to Make Binary String Coherent — Medium
// https://leetcode.com/problems/minimum-flips-to-make-binary-string-coherent/
// Submission 2208902588 — Accepted, JavaScript (999/999 testcases)
//
// My thinking: same idea as the Python version — a coherent string
// has no "011" or "110" as a subsequence, and that leaves only four
// possible shapes. With no '1' at all the string is all 0s, and with
// three or more 1s every shape except all 1s contains one of the
// forbidden subsequences, so the shapes are: all 0s, all 1s, exactly
// one 1 (0* 1 0*), and a 1 at each end with only 0s between them
// (1 0* 1). I price each shape by counting how many positions differ
// from it — for the single-1 shape I try the 1 at every position —
// and take the cheapest of the four, which is O(n) time.
/**
 * @param {string} s
 * @return {number}
 */
var minFlips = function(s) {
    const n = s.length;
    let ones = 0;
    for (const ch of s) if (ch === '1') ones++;
    const zeros = n - ones;
    let best = Math.min(ones, zeros);
    for (let i = 0; i < n; i++) {
        const cost = (s[i] === '0' ? 1 : 0) + (ones - (s[i] === '1' ? 1 : 0));
        best = Math.min(best, cost);
    }
    if (n >= 2) {
        let cost = (s[0] === '0' ? 1 : 0) + (s[n - 1] === '0' ? 1 : 0);
        for (let i = 1; i < n - 1; i++) if (s[i] === '1') cost++;
        best = Math.min(best, cost);
    }
    return best;
};

// LeetCode 3713. Longest Balanced Substring I — Medium
// https://leetcode.com/problems/longest-balanced-substring-i/
// Submission 2208193540 — Accepted, TypeScript (1701/1701)
//
// My thinking: same idea as the Python version — a substring
// is balanced when every distinct letter in it occurs the
// same number of times. For each fixed left end I expand the
// right end one letter at a time, tracking how many distinct
// letters the window has (d) and the largest frequency of
// any letter in it (mx). The window is balanced exactly when
// its length equals d * mx: every frequency is at most mx,
// so if the total length is d copies of mx, every letter
// must occur exactly mx times. I keep the longest window
// where that equality holds. With n <= 1000 the O(n^2) scan
// is fast enough, using O(1) extra space for the 26 letter
// counts.
function longestBalanced(s: string): number {
    const n = s.length;
    let best = 0;
    for (let left = 0; left < n; left++) {
        const counts = new Array<number>(26).fill(0);
        let distinct = 0;
        let maxFreq = 0;
        for (let right = left; right < n; right++) {
            const idx = s.charCodeAt(right) - 97;
            if (counts[idx] === 0) {
                distinct++;
            }
            counts[idx]++;
            if (counts[idx] > maxFreq) {
                maxFreq = counts[idx];
            }
            const length = right - left + 1;
            if (length === distinct * maxFreq && length > best) {
                best = length;
            }
        }
    }
    return best;
};

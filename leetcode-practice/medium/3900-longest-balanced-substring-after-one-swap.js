// LeetCode 3900. Longest Balanced Substring After One Swap — Medium
// https://leetcode.com/problems/longest-balanced-substring-after-one-swap/
// Submission 2208886000 — Accepted, JavaScript (992/992 testcases)
//
// My thinking: I turn the string into a running balance where '0'
// adds 1 and '1' subtracts 1, so a substring is balanced exactly when
// its two prefix balances match. One swap can fix a substring whose
// balance is +2 (two extra '0's) by swapping one of its '0's with a
// '1' from outside it, or a balance of -2 the mirror-image way — any
// other balance is beyond one swap's reach, and balance 0 needs no
// swap at all. For balance 0 the longest substring comes from the
// first and last occurrence of each prefix balance. For +2 and -2 I
// also need the swapped-in character to actually exist outside the
// substring, and that fails only when the substring swallows every
// '1' (or every '0') in the string. I handle that with two restricted
// scans: one that only allows substrings starting after the first such
// character, so one is guaranteed to sit on the left, and one that
// only allows substrings ending at or before the last such character,
// so one is guaranteed to sit on the right. Every fixable substring
// has its outside character on one side or the other, so the best of
// the three scans is the answer.
/**
 * @param {string} s
 * @return {number}
 */
var longestBalanced = function(s) {
    const n = s.length;
    const pref = new Array(n + 1).fill(0);
    for (let i = 0; i < n; i++) {
        pref[i + 1] = pref[i] + (s[i] === '0' ? 1 : -1);
    }

    let ans = 0;
    // Balance 0: no swap needed, longest span per prefix value.
    const first = new Map();
    for (let r = 0; r <= n; r++) {
        if (first.has(pref[r])) {
            ans = Math.max(ans, r - first.get(pref[r]));
        } else {
            first.set(pref[r], r);
        }
    }

    function longestWithDelta(delta, ch) {
        const firstPos = s.indexOf(ch);
        const lastPos = s.lastIndexOf(ch);
        if (firstPos === -1) return 0;
        let best = 0;
        // Scan A: left edge past the first ch, so a ch sits outside
        // on the left.
        let seen = new Map();
        for (let r = 0; r <= n; r++) {
            if (r > firstPos && !seen.has(pref[r])) seen.set(pref[r], r);
            const want = pref[r] - delta;
            if (seen.has(want)) best = Math.max(best, r - seen.get(want));
        }
        // Scan B: right edge at or before the last ch, so a ch sits
        // outside on the right.
        seen = new Map();
        for (let r = 0; r <= Math.min(n, lastPos); r++) {
            if (!seen.has(pref[r])) seen.set(pref[r], r);
            const want = pref[r] - delta;
            if (seen.has(want)) best = Math.max(best, r - seen.get(want));
        }
        return best;
    }

    // Balance +2 needs a '1' outside; balance -2 needs a '0' outside.
    ans = Math.max(ans, longestWithDelta(2, '1'));
    ans = Math.max(ans, longestWithDelta(-2, '0'));
    return ans;
};

// LeetCode 3458. Select K Disjoint Special Substrings — Medium
// https://leetcode.com/problems/select-k-disjoint-special-substrings/
// Submission 2207428661 — Accepted, JavaScript
//
// My thinking: a substring is special when every character inside it
// appears nowhere outside it, and it is not the whole string. For a
// fixed start i, the smallest substring starting at i that can be
// special is forced: it must stretch to the last occurrence of every
// character it contains. I expand the end to the last occurrence of
// each character I meet, and I also check the trap an earlier attempt
// fell into — if any character inside has its FIRST occurrence before
// i, it also appears outside the substring, so the interval is not
// special and I throw it away. (That was the Wrong Answer in the
// earlier Python attempt, submission 2207417460: it only stretched the
// end to last occurrences and counted intervals holding a character
// that also appears before the start.) A longer special substring
// starting at the same i ends later, so it can never beat the smallest
// one for packing disjoint pieces. Then it is plain interval
// scheduling: sort the special intervals by their end and greedily take
// each one that starts after the last one taken. That gives the most
// disjoint special substrings, and I answer whether that count
// reaches k.

/**
 * @param {string} s
 * @param {number} k
 * @return {boolean}
 */
var maxSubstringLength = function(s, k) {
    const n = s.length;
    const first = {};
    const last = {};
    for (let i = 0; i < n; i++) {
        if (!(s[i] in first)) first[s[i]] = i;
        last[s[i]] = i;
    }

    // Smallest candidate special substring for each start.
    const intervals = [];
    for (let i = 0; i < n; i++) {
        let end = last[s[i]];
        let j = i;
        let ok = true;
        while (j <= end) {
            // The trap: a character whose first occurrence is before
            // i also appears outside this substring, so it is not
            // special however far the end stretches.
            if (first[s[j]] < i) {
                ok = false;
                break;
            }
            end = Math.max(end, last[s[j]]);
            j++;
        }
        if (ok && !(i === 0 && end === n - 1)) {
            intervals.push([i, end]);
        }
    }

    // Greedy by earliest finishing end: most disjoint intervals.
    intervals.sort((a, b) => a[1] - b[1]);
    let count = 0;
    let prevEnd = -1;
    for (const [a, b] of intervals) {
        if (a > prevEnd) {
            count++;
            prevEnd = b;
            if (count >= k) return true;
        }
    }
    return count >= k;
};

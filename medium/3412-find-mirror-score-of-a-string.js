// LeetCode 3412. Find Mirror Score of a String — Medium
// https://leetcode.com/problems/find-mirror-score-of-a-string/
// Submission 2207319725 — Accepted, JavaScript
//
// My thinking: the mirror of a letter is the letter the same distance
// from the other end of the alphabet, so the mirror of s[i] is the
// letter at index 25 - (s[i] - 'a'). At each position I need the closest
// still unmarked index holding that mirror letter, and a stack per
// letter gives exactly that: the top of the mirror letter's stack is the
// nearest unmarked match, because nearer matches are pushed later and
// matched ones are popped. If the stack is non-empty I pop it, mark both
// positions by not pushing the current one, and add i - j to the score;
// otherwise I push i onto its own letter's stack for later.

/**
 * @param {string} s
 * @return {number}
 */
var calculateScore = function(s) {
    const stacks = Array.from({length: 26}, () => []);
    let score = 0;
    for (let i = 0; i < s.length; i++) {
        const c = s.charCodeAt(i) - 97;
        const m = 25 - c;
        if (stacks[m].length > 0) {
            const j = stacks[m].pop();
            score += i - j;
        } else {
            stacks[c].push(i);
        }
    }
    return score;
};

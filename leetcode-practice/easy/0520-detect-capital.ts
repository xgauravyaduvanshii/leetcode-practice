// LeetCode 520. Detect Capital — Easy
// https://leetcode.com/problems/detect-capital/
// Submission 2213552553 — Accepted, TypeScript

// My thinking: A word uses capitals correctly in exactly three ways —
// all capitals, all lowercase, or only the first letter capital. I check
// each of those three directly.
function detectCapitalUse(word: string): boolean {
    const allUpper = word === word.toUpperCase();
    const allLower = word === word.toLowerCase();
    const titleCase =
        word[0] === word[0].toUpperCase() &&
        word.slice(1) === word.slice(1).toLowerCase();
    return allUpper || allLower || titleCase;
}

// LeetCode 290. Word Pattern — Easy
// https://leetcode.com/problems/word-pattern/
// Submission 2213368536 — Accepted, TypeScript

// My thinking: Split the sentence into words and check that the pattern
// letters and the words map to each other consistently in both directions.
function wordPattern(pattern: string, s: string): boolean {
    const words = s.split(" ");
    if (pattern.length !== words.length) {
        return false;
    }
    const charToWord = new Map<string, string>();
    const wordToChar = new Map<string, string>();
    for (let i = 0; i < pattern.length; i++) {
        const ch = pattern[i];
        const word = words[i];
        if (charToWord.has(ch) && charToWord.get(ch) !== word) {
            return false;
        }
        if (wordToChar.has(word) && wordToChar.get(word) !== ch) {
            return false;
        }
        charToWord.set(ch, word);
        wordToChar.set(word, ch);
    }
    return true;
}

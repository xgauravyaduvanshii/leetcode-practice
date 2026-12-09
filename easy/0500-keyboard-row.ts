// LeetCode 500. Keyboard Row — Easy
// https://leetcode.com/problems/keyboard-row/
// Submission 2213437940 — Accepted, TypeScript

// My thinking: Check each word against the three keyboard rows, keeping
// it only when all of its letters come from a single row.
function findWords(words: string[]): string[] {
    const rows = ["qwertyuiop", "asdfghjkl", "zxcvbnm"];
    const result: string[] = [];
    for (const word of words) {
        const lower = word.toLowerCase();
        for (const row of rows) {
            if ([...lower].every((ch) => row.includes(ch))) {
                result.push(word);
                break;
            }
        }
    }
    return result;
}

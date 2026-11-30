// LeetCode 2957. Remove Adjacent Almost-Equal Characters — Medium
// https://leetcode.com/problems/remove-adjacent-almost-equal-characters/
// Submission 2206133441 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — scan left to
// right; when two neighbours differ by at most 1, change the right
// one, count one operation, and skip past it so the fix can never
// create a new clash.
function removeAlmostEqualCharacters(word: string): number {
    let ans = 0;
    let i = 1;
    while (i < word.length) {
        if (Math.abs(word.charCodeAt(i) - word.charCodeAt(i - 1)) <= 1) {
            ans++;
            i += 2;
        } else {
            i++;
        }
    }
    return ans;
};

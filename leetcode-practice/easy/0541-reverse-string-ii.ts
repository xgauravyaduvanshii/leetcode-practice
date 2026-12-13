// LeetCode 541. Reverse String II — Easy
// https://leetcode.com/problems/reverse-string-ii/
// Submission 2213555058 — Accepted, TypeScript

// My thinking: I go through the string in blocks of 2k. In each block I
// reverse only the first k characters and leave the rest as they are.
// If the last block is shorter than k it just reverses whatever is left.
function reverseStr(s: string, k: number): string {
    const chars = s.split("");
    for (let i = 0; i < chars.length; i += 2 * k) {
        let left = i;
        let right = Math.min(i + k - 1, chars.length - 1);
        while (left < right) {
            const tmp = chars[left];
            chars[left] = chars[right];
            chars[right] = tmp;
            left++;
            right--;
        }
    }
    return chars.join("");
}

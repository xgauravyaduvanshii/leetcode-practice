// LeetCode 345. Reverse Vowels of a String — Easy
// https://leetcode.com/problems/reverse-vowels-of-a-string/
// Submission 2213383502 — Accepted, TypeScript

// My thinking: Collect the vowels in order, then write them back into
// the vowel positions in reverse order, leaving consonants untouched.
function reverseVowels(s: string): string {
    const vowels = new Set(["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]);
    const chars = s.split("");
    const found: string[] = [];
    for (const ch of chars) {
        if (vowels.has(ch)) {
            found.push(ch);
        }
    }
    for (let i = 0; i < chars.length; i++) {
        if (vowels.has(chars[i])) {
            chars[i] = found.pop()!;
        }
    }
    return chars.join("");
}

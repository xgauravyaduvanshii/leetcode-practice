// LeetCode 344. Reverse String — Easy
// https://leetcode.com/problems/reverse-string/
// Submission 2213380892 — Accepted, TypeScript

// My thinking: Swap characters from both ends moving toward the middle,
// reversing the array in place.
function reverseString(s: string[]): void {
    let left = 0;
    let right = s.length - 1;
    while (left < right) {
        const temp = s[left];
        s[left] = s[right];
        s[right] = temp;
        left++;
        right--;
    }
}

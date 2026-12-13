// LeetCode 20. Valid Parentheses — Easy
// https://leetcode.com/problems/valid-parentheses/
// Submission 2213248242 — Accepted, TypeScript

// My thinking: I push every opening bracket onto a stack and pop it when
// its matching closer arrives; any mismatch, or anything left on the
// stack at the end, means the string is not valid.
function isValid(s: string): boolean {
    const pairs: Record<string, string> = { ')': '(', ']': '[', '}': '{' };
    const stack: string[] = [];
    for (const ch of s) {
        if (ch === '(' || ch === '[' || ch === '{') {
            stack.push(ch);
        } else {
            if (stack.pop() !== pairs[ch]) return false;
        }
    }
    return stack.length === 0;
}

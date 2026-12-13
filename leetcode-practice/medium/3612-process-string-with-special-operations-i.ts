// LeetCode 3612. Process String with Special Operations I — Medium
// https://leetcode.com/problems/process-string-with-special-operations-i/
// Submission 2207877872 — Accepted, TypeScript (969/969)
//
// My thinking: same idea as the Python version — a direct
// simulation over the string, left to right. A lowercase letter
// is appended, '*' drops the last character if there is one, '#'
// duplicates the whole current result, and '%' reverses it. The
// input is at most 20 characters, so the result stays small and
// a plain array is fast enough.
function processStr(s: string): string {
    let res: string[] = [];
    for (const ch of s) {
        if (ch === "*") {
            if (res.length > 0) res.pop();
        } else if (ch === "#") {
            res = [...res, ...res];
        } else if (ch === "%") {
            res.reverse();
        } else {
            res.push(ch);
        }
    }
    return res.join("");
}

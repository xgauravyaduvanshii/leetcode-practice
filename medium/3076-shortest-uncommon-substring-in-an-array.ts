// LeetCode 3076. Shortest Uncommon Substring in an Array — Medium
// https://leetcode.com/problems/shortest-uncommon-substring-in-an-array/
// Submission 2206416353 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — for each string
// try lengths from 1 upward, and among the substrings of that
// length in lexicographic order keep the first one that appears in
// no other string; the first length that yields one is the answer.
function shortestUncommonSubstring(arr: string[]): string[] {
    const n = arr.length;
    const ans: string[] = [];
    for (let i = 0; i < n; i++) {
        let found = "";
        outer:
        for (let len = 1; len <= arr[i].length; len++) {
            const subs = new Set<string>();
            for (let s = 0; s + len <= arr[i].length; s++) subs.add(arr[i].slice(s, s + len));
            const sorted = [...subs].sort();
            for (const t of sorted) {
                let ok = true;
                for (let j = 0; j < n; j++) {
                    if (j !== i && arr[j].includes(t)) { ok = false; break; }
                }
                if (ok) { found = t; break outer; }
            }
        }
        ans.push(found);
    }
    return ans;
}

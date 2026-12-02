// LeetCode 3703. Remove K-Balanced Substrings — Medium
// https://leetcode.com/problems/remove-k-balanced-substrings/
// Submission 2208188731 — Accepted, JavaScript (1014/1014)
//
// My thinking: same idea as the Python version — I scan the
// string once, keeping a stack of character runs, each run a
// character together with its consecutive count. After adding
// each character, I check whether the top two runs are '('
// followed by ')' with both counts at least k: if so, those
// k '(' and k ')' form a k-balanced substring, so I subtract
// k from each run (in blocks of k, not the whole run) and
// drop any run that reaches zero. I repeat the check because
// removing a pair can expose a new '(' run directly under a
// ')' run, which may itself be removable. At the end the
// stack holds exactly the characters that survive, so I
// rebuild the string from the remaining runs. O(n) time,
// O(n) extra space.
/**
 * @param {string} s
 * @param {number} k
 * @return {string}
 */
var removeSubstring = function(s, k) {
    const stack = [];  // each entry: [character, count]
    for (const ch of s) {
        if (stack.length > 0 && stack[stack.length - 1][0] === ch) {
            stack[stack.length - 1][1]++;
        } else {
            stack.push([ch, 1]);
        }
        while (
            stack.length >= 2
            && stack[stack.length - 2][0] === "("
            && stack[stack.length - 1][0] === ")"
            && stack[stack.length - 2][1] >= k
            && stack[stack.length - 1][1] >= k
        ) {
            stack[stack.length - 2][1] -= k;
            stack[stack.length - 1][1] -= k;
            if (stack[stack.length - 1][1] === 0 && stack[stack.length - 2][1] === 0) {
                stack.pop();
                stack.pop();
            } else if (stack[stack.length - 1][1] === 0) {
                stack.pop();
            } else if (stack[stack.length - 2][1] === 0) {
                stack.splice(stack.length - 2, 1);
            }
        }
    }
    return stack.map(([ch, count]) => ch.repeat(count)).join("");
};

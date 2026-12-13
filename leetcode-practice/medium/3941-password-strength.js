// LeetCode 3941. Password Strength — Medium
// https://leetcode.com/problems/password-strength/
// Submission 2208918012 — Accepted, JavaScript (800/800 testcases)
//
// My thinking: same idea as the Python version — a character only
// counts the first time it appears, so I look at the distinct
// characters and add up what each one is worth: 1 for a lowercase
// letter, 2 for an uppercase letter, 3 for a digit, and 5 for a
// special character from "!@#$". One pass over the set of distinct
// characters gives the whole strength.

/**
 * @param {string} password
 * @return {number}
 */
var passwordStrength = function(password) {
    let total = 0;
    for (const ch of new Set(password)) {
        if (ch >= "a" && ch <= "z") {
            total += 1;
        } else if (ch >= "A" && ch <= "Z") {
            total += 2;
        } else if (ch >= "0" && ch <= "9") {
            total += 3;
        } else {  // one of ! @ # $
            total += 5;
        }
    }
    return total;
};

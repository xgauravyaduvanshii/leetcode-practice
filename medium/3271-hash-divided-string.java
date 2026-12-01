// 3271. Hash Divided String (Medium)
// https://leetcode.com/problems/hash-divided-string/
// Submission 2206966296 -- Accepted, Java

class Solution {
    public String stringHash(String s, int k) {
        // My thinking:
        // Same as the Python version: cut the string into blocks of k, add up
        // each block's letter values, take the sum mod 26, and append the
        // matching letter. One pass over the string.
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < s.length(); i += k) {
            int total = 0;
            for (int j = i; j < i + k; j++) {
                total += s.charAt(j) - 'a';
            }
            out.append((char) ('a' + total % 26));
        }
        return out.toString();
    }
}

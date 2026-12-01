// LeetCode 3503. Longest Palindrome After Substring Concatenation I — Medium
// https://leetcode.com/problems/longest-palindrome-after-substring-concatenation-i/
// Submission 2207475450 — Accepted, Java

// My thinking: same idea as the Python version — with both strings at
// most 30 long there are only about 465 substrings of each, so just
// try every pair: a substring of s (possibly empty) followed by a
// substring of t (possibly empty), and keep the longest concatenation
// that reads the same forwards and backwards. The empty substring on
// either side covers palindromes that live entirely in one string, and
// a single character is always available, so the answer is at least 1.
// Skipping pairs that cannot beat the best length found so far keeps
// the ~216k pairs fast.
class Solution {
    public int longestPalindrome(String s, String t) {
        int best = 1;
        for (int i = 0; i <= s.length(); i++) {
            for (int j = i; j <= s.length(); j++) {
                String a = s.substring(i, j);
                for (int k = 0; k <= t.length(); k++) {
                    for (int l = k; l <= t.length(); l++) {
                        String b = t.substring(k, l);
                        if (a.length() + b.length() <= best) continue;
                        String c = a + b;
                        if (isPalindrome(c)) best = c.length();
                    }
                }
            }
        }
        return best;
    }

    private boolean isPalindrome(String c) {
        int lo = 0, hi = c.length() - 1;
        while (lo < hi) {
            if (c.charAt(lo) != c.charAt(hi)) return false;
            lo++;
            hi--;
        }
        return true;
    }
}

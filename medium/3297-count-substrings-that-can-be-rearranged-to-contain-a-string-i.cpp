// LeetCode 3297. Count Substrings That Can Be Rearranged to Contain a String I — Medium
// https://leetcode.com/problems/count-substrings-that-can-be-rearranged-to-contain-a-string-i/
// Submission 2207083604 — Accepted, C++
//
// My thinking: same idea as the Python version — a substring can be
// rearranged to contain word2 exactly when it holds every letter of
// word2 at least as often, so I slide a window over word1. For each left
// edge I grow the right edge until the window covers word2's counts;
// every longer ending from that left edge is valid too, so I add
// n - right substrings, then move the left edge on and shrink by one.

class Solution {
public:
    long long validSubstringCount(string word1, string word2) {
        int need[26] = {};
        for (char ch : word2) need[ch - 'a']++;
        int missing = 0;
        for (int c : need) if (c > 0) missing++;
        int have[26] = {};
        int satisfied = 0;
        int n = word1.size();
        long long ans = 0;
        int right = 0;
        for (int left = 0; left < n; left++) {
            while (right < n && satisfied < missing) {
                int idx = word1[right] - 'a';
                have[idx]++;
                if (have[idx] == need[idx]) satisfied++;
                right++;
            }
            if (satisfied == missing) ans += n - right + 1;
            int idx = word1[left] - 'a';
            if (have[idx] == need[idx]) satisfied--;
            have[idx]--;
        }
        return ans;
    }
};

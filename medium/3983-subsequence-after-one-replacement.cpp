// LeetCode 3983. Subsequence After One Replacement — Medium
// https://leetcode.com/problems/subsequence-after-one-replacement/
// Submission 2209142067 — Accepted, C++
//
// My thinking: first I check whether s is already a subsequence of
// t. If not, one replacement lets me skip exactly one character of
// s, so I need a split point: some prefix of s matched as a
// subsequence ending before some position, and the rest of s matched
// starting after it. I precompute pref[i], the earliest end in t of
// matching s[:i], by scanning t once from the left, and pos[i], the
// latest start in t of matching s[i:], by scanning once from the
// right. Then for each split i the replacement works exactly when
// pref[i] < pos[i + 1], because the two matched halves do not
// overlap and the skipped character sits between them.
class Solution {
public:
    bool canMakeSubsequence(string s, string t) {
        int n = s.size(), m = t.size();
        if (n > m) return false;
        vector<int> pref(n + 1, -1);
        pref[0] = 0;
        int j = 0;
        for (int i = 0; i < n; i++) {
            while (j < m && t[j] != s[i]) j++;
            if (j == m) break;
            j++;
            pref[i + 1] = j;
        }
        if (pref[n] != -1) return true;
        vector<int> pos(n + 1, -1);
        pos[n] = m;
        j = m - 1;
        for (int i = n - 1; i >= 0; i--) {
            while (j >= 0 && t[j] != s[i]) j--;
            if (j < 0) break;
            pos[i] = j;
            j--;
        }
        for (int i = 0; i < n; i++) {
            if (pref[i] != -1 && pos[i + 1] != -1 && pref[i] < pos[i + 1]) return true;
        }
        return false;
    }
};

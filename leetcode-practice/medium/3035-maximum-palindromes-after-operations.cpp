// LeetCode 3035. Maximum Palindromes After Operations — Medium
// https://leetcode.com/problems/maximum-palindromes-after-operations/
// Submission 2206389368 — Accepted, C++
//
// My thinking: same idea as the Python version — characters move
// freely between words, so I count the pairs the whole pool holds,
// sort the word lengths from shortest to longest, and turn words
// into palindromes cheapest-first while the pairs last.
class Solution {
public:
    int maxPalindromesAfterOperations(vector<string>& words) {
        vector<int> cnt(26, 0);
        for (auto& w : words)
            for (char c : w) cnt[c - 'a']++;
        int pairs = 0;
        for (int c : cnt) pairs += c / 2;
        vector<int> lens;
        for (auto& w : words) lens.push_back((int)w.size());
        sort(lens.begin(), lens.end());
        int ans = 0;
        for (int L : lens) {
            if (pairs >= L / 2) {
                pairs -= L / 2;
                ans++;
            } else {
                break;
            }
        }
        return ans;
    }
};

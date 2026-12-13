// LeetCode 3085. Minimum Deletions to Make String K-Special — Medium
// https://leetcode.com/problems/minimum-deletions-to-make-string-k-special/
// Submission 2206552659 — Accepted, C++
//
// My thinking: same idea as the Python version — sort the 26
// letter frequencies and try each one as the lowest kept
// frequency: delete all letters rarer than it, and trim every
// letter more frequent than it + k down to that cap. The minimum
// over all choices is the answer.

class Solution {
public:
    int minimumDeletions(string word, int k) {
        vector<int> freq(26, 0);
        for (char ch : word) freq[ch - 'a']++;
        sort(freq.begin(), freq.end());
        int ans = word.size();
        for (int i = 0; i < 26; i++) {
            int del = 0;
            for (int j = 0; j < i; j++) del += freq[j];
            for (int j = i + 1; j < 26; j++) del += max(0, freq[j] - freq[i] - k);
            ans = min(ans, del);
        }
        return ans;
    }
};

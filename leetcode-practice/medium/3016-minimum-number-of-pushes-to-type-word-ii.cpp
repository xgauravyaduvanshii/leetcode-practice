// LeetCode 3016. Minimum Number of Pushes to Type Word II — Medium
// https://leetcode.com/problems/minimum-number-of-pushes-to-type-word-ii/
// Submission 2206364082 — Accepted, C++
//
// My thinking: same idea as the Python version — count each letter,
// sort the counts from largest to smallest, and charge the i-th
// letter (i / 8 + 1) pushes per occurrence, since eight keys take
// the first-press letters, the next eight the second-press ones,
// and so on.
class Solution {
public:
    int minimumPushes(string word) {
        vector<int> freq(26, 0);
        for (char c : word) freq[c - 'a']++;
        sort(freq.begin(), freq.end(), greater<int>());
        int ans = 0;
        for (int i = 0; i < 26; i++) ans += freq[i] * (i / 8 + 1);
        return ans;
    }
};

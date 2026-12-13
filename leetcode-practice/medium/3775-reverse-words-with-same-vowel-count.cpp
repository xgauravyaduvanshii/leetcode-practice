// LeetCode 3775. Reverse Words With Same Vowel Count — Medium
// https://leetcode.com/problems/reverse-words-with-same-vowel-count/
// Submission 2208436793 — Accepted, C++ (1032/1032)
//
// My thinking: only the first word sets the target, so I count its
// vowels once and then walk the remaining words one by one. A word
// whose vowel count matches the target gets reversed in place and
// every other word stays exactly as it is; joining with single
// spaces rebuilds the sentence.
class Solution {
public:
    string reverseWords(string s) {
        auto countVowels = [](const string& w) {
            int c = 0;
            for (char ch : w) {
                if (ch == 'a' || ch == 'e' || ch == 'i' || ch == 'o' || ch == 'u') {
                    c++;
                }
            }
            return c;
        };
        vector<string> words;
        string cur;
        for (char ch : s) {
            if (ch == ' ') {
                words.push_back(cur);
                cur.clear();
            } else {
                cur += ch;
            }
        }
        words.push_back(cur);
        int target = countVowels(words[0]);
        for (size_t i = 1; i < words.size(); i++) {
            if (countVowels(words[i]) == target) {
                reverse(words[i].begin(), words[i].end());
            }
        }
        string result;
        for (size_t i = 0; i < words.size(); i++) {
            if (i > 0) {
                result += ' ';
            }
            result += words[i];
        }
        return result;
    }
};

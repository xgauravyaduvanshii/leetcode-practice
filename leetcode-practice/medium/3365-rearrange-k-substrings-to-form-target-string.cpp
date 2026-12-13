// LeetCode 3365. Rearrange K Substrings to Form Target String — Medium
// https://leetcode.com/problems/rearrange-k-substrings-to-form-target-string/
// Submission 2207247343 — Accepted, C++
//
// My thinking: splitting s into k equal pieces is forced: every piece
// has length n / k, so the only freedom is the order the pieces end up
// in. That means t is reachable exactly when its pieces are the same
// multiset as s's pieces — same pieces, same counts, in any order. I
// cut both strings into their k chunks, sort the two lists of chunks,
// and check they match exactly.

#include <algorithm>
#include <string>
#include <vector>
using namespace std;

class Solution {
public:
    bool isPossibleToRearrange(string s, string t, int k) {
        int m = (int)s.size() / k;
        vector<string> a, b;
        for (int i = 0; i < (int)s.size(); i += m) {
            a.push_back(s.substr(i, m));
            b.push_back(t.substr(i, m));
        }
        sort(a.begin(), a.end());
        sort(b.begin(), b.end());
        return a == b;
    }
};

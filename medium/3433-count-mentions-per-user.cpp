// LeetCode 3433. Count Mentions Per User — Medium
// https://leetcode.com/problems/count-mentions-per-user/
// Submission 2207360096 — Accepted, C++
//
// My thinking: same idea as the Python version — handle events in time
// order, with a status change at a timestamp processed before any
// message at that same timestamp. Each user is offline from their
// OFFLINE event until 60 time units later, so I record when they come
// back online. Then ALL adds one to everyone, HERE adds one to everyone
// currently online, and each "id<number>" token adds one to that user,
// duplicates included.
#include <string>
#include <vector>
using namespace std;

class Solution {
public:
    vector<int> countMentions(int numberOfUsers, vector<vector<string>>& events) {
        sort(events.begin(), events.end(),
             [](const vector<string>& a, const vector<string>& b) {
                 int ta = stoi(a[1]), tb = stoi(b[1]);
                 if (ta != tb) return ta < tb;
                 // OFFLINE is processed before MESSAGE at the same time.
                 if (a[0] == "OFFLINE" && b[0] != "OFFLINE") return true;
                 return false;
             });
        vector<int> mentions(numberOfUsers, 0);
        // onlineAt[i]: the user is offline while now < onlineAt[i].
        vector<int> onlineAt(numberOfUsers, 0);
        for (auto& e : events) {
            int t = stoi(e[1]);
            if (e[0] == "OFFLINE") {
                onlineAt[stoi(e[2])] = t + 60;
            } else if (e[2] == "ALL") {
                for (int i = 0; i < numberOfUsers; i++) mentions[i]++;
            } else if (e[2] == "HERE") {
                for (int i = 0; i < numberOfUsers; i++) {
                    if (t >= onlineAt[i]) mentions[i]++;
                }
            } else {
                // Split the mentions string on spaces; each token is id<number>.
                size_t start = 0;
                while (start < e[2].size()) {
                    size_t sp = e[2].find(' ', start);
                    string tok = e[2].substr(start, sp == string::npos
                                                        ? string::npos
                                                        : sp - start);
                    mentions[stoi(tok.substr(2))]++;
                    if (sp == string::npos) break;
                    start = sp + 1;
                }
            }
        }
        return mentions;
    }
};

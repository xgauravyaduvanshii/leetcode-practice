// LeetCode 3275. K-th Nearest Obstacle Queries — Medium
// https://leetcode.com/problems/k-th-nearest-obstacle-queries/
// Submission 2206971409 — Accepted, C++
//
// My thinking: same idea as the Python version — a max-heap holds the k
// smallest distances seen so far; each new obstacle goes in, the largest
// drops out when the heap exceeds k, and the heap top is the k-th
// nearest distance (or -1 while fewer than k obstacles exist).

class Solution {
public:
    vector<int> resultsArray(vector<vector<int>>& queries, int k) {
        priority_queue<int> pq;
        vector<int> res;
        for (auto& q : queries) {
            pq.push(abs(q[0]) + abs(q[1]));
            if ((int)pq.size() > k) pq.pop();
            res.push_back((int)pq.size() == k ? pq.top() : -1);
        }
        return res;
    }
};

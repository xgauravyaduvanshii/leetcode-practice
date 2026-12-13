// LeetCode 2998. Minimum Number of Operations to Make X and Y Equal — Medium
// https://leetcode.com/problems/minimum-number-of-operations-to-make-x-and-y-equal/
// Submission 2206277725 — Accepted, C++
//
// My thinking: same idea as the Python version — this is a shortest
// path on numbers, so I search breadth-first from x. From any value
// I can go up or down by 1, or divide by 5 or 11 when it divides
// evenly. If y is above x I just climb up, and the answer is y - x.
// Otherwise I cap the search at x + (x - y), because going any
// higher than that can only add extra steps on the way back down;
// the first time the search reaches y, its distance is the fewest
// operations.
class Solution {
public:
    int minimumOperationsToMakeEqual(int x, int y) {
        if (x == y) return 0;
        if (y > x) return y - x;
        int U = x + (x - y);
        vector<int> dist(U + 1, -1);
        queue<int> q;
        q.push(x);
        dist[x] = 0;
        while (!q.empty()) {
            int v = q.front(); q.pop();
            int d = dist[v];
            vector<int> nxt = {v - 1, v + 1};
            if (v % 11 == 0) nxt.push_back(v / 11);
            if (v % 5 == 0) nxt.push_back(v / 5);
            for (int nb : nxt) {
                if (nb == y) return d + 1;
                if (nb >= 1 && nb <= U && dist[nb] == -1) {
                    dist[nb] = d + 1;
                    q.push(nb);
                }
            }
        }
        return x - y;
    }
};

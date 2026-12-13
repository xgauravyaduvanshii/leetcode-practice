// LeetCode 3508. Implement Router — Medium
// https://leetcode.com/problems/implement-router/
// Submission 2207555966 — Accepted, C++ (753/753)
//
// My thinking: same idea as the Python version — a FIFO deque of the
// stored packets plus a set of the triples currently stored, so a
// duplicate add and an eviction are both cheap. Each destination
// keeps its own timestamp list (sorted for free, because addPacket
// calls arrive in non-decreasing timestamp order) and a head index
// that only moves forward when packets are forwarded, so getCount
// binary searches just the live suffix for the [startTime, endTime]
// window. A full router evicts by forwarding its oldest packet.
#include <bits/stdc++.h>
using namespace std;

class Router {
public:
    int limit;
    deque<array<int, 3>> q;
    set<array<int, 3>> seen;
    unordered_map<int, vector<int>> ts;
    unordered_map<int, int> head;

    Router(int memoryLimit) : limit(memoryLimit) {}

    bool addPacket(int source, int destination, int timestamp) {
        array<int, 3> key = {source, destination, timestamp};
        if (seen.count(key)) return false;
        if ((int)q.size() == limit) forwardPacket();
        seen.insert(key);
        q.push_back(key);
        if (!ts.count(destination)) {
            ts[destination] = vector<int>();
            head[destination] = 0;
        }
        ts[destination].push_back(timestamp);
        return true;
    }

    vector<int> forwardPacket() {
        if (q.empty()) return {};
        auto p = q.front();
        q.pop_front();
        seen.erase(p);
        head[p[1]]++;
        return {p[0], p[1], p[2]};
    }

    int getCount(int destination, int startTime, int endTime) {
        if (!ts.count(destination)) return 0;
        auto &v = ts[destination];
        int h = head[destination];
        auto it1 = lower_bound(v.begin() + h, v.end(), startTime);
        auto it2 = upper_bound(v.begin() + h, v.end(), endTime);
        return int(it2 - it1);
    }
};

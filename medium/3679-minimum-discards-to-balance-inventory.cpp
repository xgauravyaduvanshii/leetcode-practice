// LeetCode 3679. Minimum Discards to Balance Inventory — Medium
// https://leetcode.com/problems/minimum-discards-to-balance-inventory/
// Submission 2208087909 — Accepted, C++ (543/543)
//
// My thinking: same idea as the Python version — the rule is
// forced: an arrival must be discarded exactly when keeping
// it would put its type over m times among the kept arrivals
// in the current w-day window, and keeping it whenever it is
// allowed can never hurt, because a kept arrival only
// occupies one of its type's m slots. I walk the arrivals
// left to right, keeping a queue of the kept arrivals (day,
// type) and a count per type inside the window (types are
// at most 1e5, so a plain vector works). Before deciding
// about day i I drop the kept arrivals older than day
// i - w + 1 from the queue — only kept arrivals are ever
// removed, discarded ones were never in the window. If the
// arriving type already appears m times I discard this
// arrival; otherwise I keep it and record it. Every discard
// is unavoidable and every keep is safe, so the greedy count
// is minimal. O(n) time, O(n) extra space.
class Solution {
public:
    int minArrivalsToDiscard(vector<int>& arrivals, int w, int m) {
        deque<pair<int, int>> kept;
        vector<int> counts(100001, 0);
        int discards = 0;
        for (int day = 0; day < (int)arrivals.size(); day++) {
            int type = arrivals[day];
            while (!kept.empty() && kept.front().first <= day - w) {
                counts[kept.front().second]--;
                kept.pop_front();
            }
            if (counts[type] >= m) {
                discards++;
            } else {
                counts[type]++;
                kept.emplace_back(day, type);
            }
        }
        return discards;
    }
};

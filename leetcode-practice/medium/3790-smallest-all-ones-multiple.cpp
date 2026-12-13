// LeetCode 3790. Smallest All-Ones Multiple — Medium
// https://leetcode.com/problems/smallest-all-ones-multiple/
// Submission 2208547930 — Accepted, C++ (1000/1000)
//
// My thinking: when building 1, 11, 111, ... only the remainder mod k
// matters, not the huge number itself. There are only k possible
// remainders, so if a remainder repeats before reaching 0, the
// sequence cycles forever and no all-ones multiple exists. I track
// seen remainders, extend each step by rem * 10 + 1 (mod k), and count
// the digits until the remainder hits 0.
class Solution {
public:
    int minAllOneMultiple(int k) {
        long long rem = 1 % k;
        int length = 1;
        unordered_set<long long> seen;
        seen.insert(rem);
        while (rem != 0) {
            rem = (rem * 10 + 1) % k;
            ++length;
            if (seen.count(rem)) return -1;
            seen.insert(rem);
        }
        return length;
    }
};

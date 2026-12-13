// LeetCode 3479. Fruits Into Baskets III — Medium
// https://leetcode.com/problems/fruits-into-baskets-iii/
// Submission 2207459311 — Accepted, C++

// My thinking: each fruit needs the leftmost still-free basket whose
// capacity is at least the fruit's quantity, so I need a structure
// that finds that basket and marks it used, fast. A segment tree over
// the baskets storing the maximum remaining capacity in each range
// does both: walk down from the root, always going left when the left
// child's max is big enough, and you land on the leftmost basket that
// fits; then set that leaf to 0 (used) and refresh the maxes on the
// way back up. Each fruit costs O(log n), giving O(n log n) overall.
class Solution {
public:
    int numOfUnplacedFruits(vector<int>& fruits, vector<int>& baskets) {
        int n = (int)baskets.size();
        int size = 1;
        while (size < n) size *= 2;
        vector<int> tree(2 * size, 0);
        for (int i = 0; i < n; i++) tree[size + i] = baskets[i];
        for (int i = size - 1; i >= 1; i--) tree[i] = max(tree[2 * i], tree[2 * i + 1]);
        int unplaced = 0;
        for (int f : fruits) {
            if (tree[1] < f) {
                unplaced++;
                continue;
            }
            // Walk down to the leftmost basket with capacity >= f.
            int i = 1;
            while (i < size) i = tree[2 * i] >= f ? 2 * i : 2 * i + 1;
            tree[i] = 0;  // mark the basket used
            for (i /= 2; i >= 1; i /= 2) tree[i] = max(tree[2 * i], tree[2 * i + 1]);
        }
        return unplaced;
    }
};

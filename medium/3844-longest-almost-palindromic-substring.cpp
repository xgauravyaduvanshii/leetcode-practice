// LeetCode 3844. Longest Almost-Palindromic Substring — Medium
// https://leetcode.com/problems/longest-almost-palindromic-substring/
// Submission 2208721864 — Accepted, C++ (1069/1069)
//
// My thinking: a substring is almost-palindromic when deleting exactly
// one of its characters leaves a palindrome — and a palindrome itself
// always qualifies, because deleting its middle character (or one of
// the two middle characters) leaves a shorter palindrome. So I am
// looking for the longest substring that is a palindrome, or a
// palindrome with one extra character inserted anywhere.
//
// I expand around every centre, the way you would for longest
// palindromic substring, keeping the current window [l..r] a
// palindrome (or, once the one deletion is used, a palindrome once
// that deleted character is ignored). Expanding one step outwards
// compares the two new end characters: if they match, the window
// stays a palindrome and I keep going. On the first mismatch the
// deleted character has to be one of those two ends, so I try both
// skips — deleting the left end works when the character just inside
// it matches the right end, and deleting the right end works when
// the character just inside it matches the left end — and I follow
// both branches, since either could lead further. Finally, a
// palindrome core plus one extra character on either end is also
// almost-palindromic (just delete that extra end character), so at
// every palindrome window I also count one character longer on each
// side. Every length-2 substring qualifies (delete one character,
// one character is left), so the answer is at least 2.
class Solution {
public:
    int almostPalindromic(string s) {
        int n = (int)s.size();
        if (n <= 2) return n;
        int best = 2; // every length-2 substring is almost-palindromic

        // Explore every window reachable from the palindrome [l..r]
        // by expanding outwards, using the single deletion at most
        // once. A stack holds the extra branch when both skips are
        // possible at the same mismatch.
        auto expand = [&](int l, int r) {
            std::vector<std::tuple<int, int, bool>> stack;
            stack.emplace_back(l, r, false);
            while (!stack.empty()) {
                auto [cl, cr, skipped] = stack.back();
                stack.pop_back();
                while (true) {
                    best = std::max(best, cr - cl + 1);
                    if (!skipped) {
                        // [cl..cr] is a palindrome, so one extra end
                        // character on either side is still fine.
                        if (cl > 0) best = std::max(best, cr - cl + 2);
                        if (cr + 1 < n) best = std::max(best, cr - cl + 2);
                    }
                    if (cl == 0 || cr == n - 1) break;
                    if (s[cl - 1] == s[cr + 1]) {
                        cl--;
                        cr++;
                        continue;
                    }
                    if (skipped) break;
                    // First mismatch: the deleted character must be
                    // s[cl-1] or s[cr+1]; try both branches.
                    if (cl - 2 >= 0 && s[cl - 2] == s[cr + 1])
                        stack.emplace_back(cl - 2, cr + 1, true);
                    if (cr + 2 < n && s[cl - 1] == s[cr + 2])
                        stack.emplace_back(cl - 1, cr + 2, true);
                    break;
                }
            }
        };

        for (int c = 0; c < n; ++c) {
            expand(c, c);
            if (c + 1 < n && s[c] == s[c + 1]) expand(c, c + 1);
        }
        return best;
    }
};

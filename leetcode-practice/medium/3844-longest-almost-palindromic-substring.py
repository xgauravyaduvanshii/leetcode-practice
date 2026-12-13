# LeetCode 3844. Longest Almost-Palindromic Substring — Medium
# https://leetcode.com/problems/longest-almost-palindromic-substring/
# Submission 2208720467 — Accepted, Python3 (1069/1069)
#
# My thinking: a substring is almost-palindromic when deleting exactly
# one of its characters leaves a palindrome — and a palindrome itself
# always qualifies, because deleting its middle character (or one of
# the two middle characters) leaves a shorter palindrome. So I am
# looking for the longest substring that is a palindrome, or a
# palindrome with one extra character inserted anywhere.
#
# I expand around every centre, the way you would for longest
# palindromic substring, keeping the current window [l..r] a
# palindrome (or, once the one deletion is used, a palindrome once
# that deleted character is ignored). Expanding one step outwards
# compares the two new end characters: if they match, the window
# stays a palindrome and I keep going. On the first mismatch the
# deleted character has to be one of those two ends, so I try both
# skips — deleting the left end works when the character just inside
# it matches the right end, and deleting the right end works when
# the character just inside it matches the left end — and I follow
# both branches, since either could lead further. Finally, a
# palindrome core plus one extra character on either end is also
# almost-palindromic (just delete that extra end character), so at
# every palindrome window I also count one character longer on each
# side. Every length-2 substring qualifies (delete one character,
# one character is left), so the answer is at least 2.
class Solution:
    def almostPalindromic(self, s: str) -> int:
        n = len(s)
        if n <= 2:
            return n
        best = 2  # every length-2 substring is almost-palindromic

        def expand(l, r):
            # Explore every window reachable from the palindrome [l..r]
            # by expanding outwards, using the single deletion at most
            # once. A stack holds the extra branch when both skips
            # are possible at the same mismatch.
            nonlocal best
            stack = [(l, r, False)]
            while stack:
                l, r, skipped = stack.pop()
                while True:
                    if r - l + 1 > best:
                        best = r - l + 1
                    if not skipped:
                        # [l..r] is a palindrome, so one extra end
                        # character on either side is still fine.
                        if l > 0 and r - l + 2 > best:
                            best = r - l + 2
                        if r < n - 1 and r - l + 2 > best:
                            best = r - l + 2
                    if l == 0 or r == n - 1:
                        break
                    if s[l - 1] == s[r + 1]:
                        l -= 1
                        r += 1
                        continue
                    if skipped:
                        break
                    # First mismatch: the deleted character must be
                    # s[l-1] or s[r+1]; try both branches.
                    if l - 2 >= 0 and s[l - 2] == s[r + 1]:
                        stack.append((l - 2, r + 1, True))
                    if r + 2 < n and s[l - 1] == s[r + 2]:
                        stack.append((l - 1, r + 2, True))
                    break

        for c in range(n):
            expand(c, c)
            if c + 1 < n and s[c] == s[c + 1]:
                expand(c, c + 1)
        return best

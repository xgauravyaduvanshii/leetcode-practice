# LeetCode 4036. Lexicographically Largest String After Pair Transformations — Medium
# https://leetcode.com/problems/lexicographically-largest-string-after-pair-transformations/
# Submission 2209310694 — Accepted, Python3
#
# My thinking: merging two equal adjacent letters into the next
# letter is exactly binary carrying — "aa" is 2, "b" is 2, "bb"
# is 4, "c" is 4 — so x copies of 'a' collapse to the binary
# expansion of x: bit k set means one letter chr(97 + k). That
# multiset of letters is fixed no matter how I merge, so the
# lexicographically largest string is just those letters written
# from the highest letter down to 'a'.
class Solution:
    def largestString(self, nums: list[int]) -> list[str]:
        ans = []
        for x in nums:
            chars = []
            rem = x
            for k in range(25, -1, -1):
                p = 1 << k
                c = rem // p
                if c:
                    chars.append(chr(97 + k) * c)
                    rem -= c * p
            ans.append("".join(chars))
        return ans

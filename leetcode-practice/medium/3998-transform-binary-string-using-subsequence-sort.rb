# LeetCode 3998. Transform Binary String Using Subsequence Sort — Medium
# https://leetcode.com/problems/transform-binary-string-using-subsequence-sort/
# Submission 2209171548 — Accepted, Ruby
#
# My thinking: the target string must have the same number of '1's
# as s, and after sorting any subsequence the result is reachable
# exactly when every prefix of the result has no more '1's than
# the same prefix of s (the '1's can only be pushed right). So for
# each pattern I must place the needed number of '1's into its '?'
# slots so that the prefix condition holds everywhere. Putting the
# '1's on the rightmost '?' positions keeps every prefix as small
# as possible, which is the best chance of satisfying the condition.
# Instead of building the string I merge the fixed '1' positions
# with the rightmost '?' positions in order and check each merged
# '1' against the matching '1' position in s: the prefix condition
# holds exactly when no merged '1' sits earlier than the one in s.
# @param {String} s
# @param {String[]} strs
# @return {Boolean[]}
def transform_str(s, strs)
  n = s.length
  k = s.count('1')
  # Positions of '1's in s.
  s_ones = []
  sb = s.bytes
  i = 0
  while i < n
    s_ones << i if sb[i] == 49
    i += 1
  end
  ans = []
  strs.each do |pat|
    pb = pat.bytes
    f = []
    q = []
    i = 0
    while i < n
      b = pb[i]
      if b == 49
        f << i
      elsif b == 63
        q << i
      end
      i += 1
    end
    need = k - f.length
    if need < 0 || need > q.length
      ans << false
      next
    end
    # Merge the fixed '1' positions with the rightmost `need` '?' positions;
    # the prefix condition holds exactly when every merged one is not
    # earlier than the corresponding one in s.
    qi = q.length - need
    ql = q.length
    fi = 0
    fl = f.length
    j = 0
    ok = true
    while j < k
      if fi < fl && (qi >= ql || f[fi] <= q[qi])
        pos = f[fi]
        fi += 1
      else
        pos = q[qi]
        qi += 1
      end
      if pos < s_ones[j]
        ok = false
        break
      end
      j += 1
    end
    ans << ok
  end
  ans
end

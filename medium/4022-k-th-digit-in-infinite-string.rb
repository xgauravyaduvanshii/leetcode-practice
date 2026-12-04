# LeetCode 4022. K-th Digit in Infinite String — Medium
# https://leetcode.com/problems/k-th-digit-in-infinite-string/
# Submission 2209291463 — Accepted, Ruby
#
# My thinking: the string is built block by block, where block b
# holds the integers 10*b through 10*b + 9 in increasing order when
# b is even and decreasing order when b is odd. total(x) counts how
# many digits the integers 1..x contribute, so total(10*b + 9) is
# the number of digits up to the end of block b. That is monotone
# in b, so I binary search the first block whose end reaches k.
# Inside that block, the position tells me which integer it is
# (counting from the low end for even b, from the high end for odd
# b) and which digit of that integer to take.
def kth_digit(k)
    total = lambda do |x|
        (1..18).sum do |d|
            low = 10 ** (d - 1)
            next 0 if low > x
            high = [x, 10 ** d - 1].min
            (high - low + 1) * d
        end
    end
    return k if k <= 9
    lo = 0
    hi = k
    while lo < hi
        mid = (lo + hi) / 2
        if total.call(10 * mid + 9) >= k
            hi = mid
        else
            lo = mid + 1
        end
    end
    b = lo
    prev = b > 0 ? total.call(10 * (b - 1) + 9) : 0
    pos = k - prev
    d = (10 * b).to_s.length
    idx = (pos - 1) / d
    num = b.even? ? 10 * b + idx : 10 * b + 9 - idx
    num.to_s[(pos - 1) % d].to_i
end

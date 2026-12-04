// LeetCode 4076. Longest Resilient Subarray II — Medium
// https://leetcode.com/problems/longest-resilient-subarray-ii/
// Submission 2209449829 — Accepted, Go
//
// My thinking: same idea as the Python version — part II has the same
// definition as part I (only the limits are larger). Deleting one
// element from a subarray must leave a sum divisible by k, for every
// position, which forces all elements of the subarray to share the
// same remainder r mod k, and the total to satisfy (length-1)*r == 0
// (mod k). I scan the maximal blocks of equal remainder; a block
// with r = 0 contributes its whole length, and otherwise, with
// m = k / gcd(r, k), the longest resilient piece inside a block of
// length L is 1 + ((L-1)/m)*m.
func gcd(a, b int) int {
    for b != 0 {
        a, b = b, a%b
    }
    return a
}

func resilientSubarray(nums []int, k int) int {
    ans := 1
    n := len(nums)
    i := 0
    for i < n {
        r := ((nums[i] % k) + k) % k
        j := i
        for j < n && ((nums[j] % k) + k) % k == r {
            j++
        }
        length := j - i
        if r == 0 {
            if length > ans {
                ans = length
            }
        } else {
            m := k / gcd(r, k)
            if v := 1 + ((length-1)/m)*m; v > ans {
                ans = v
            }
        }
        i = j
    }
    return ans
}

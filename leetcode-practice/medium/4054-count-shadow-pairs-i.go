// LeetCode 4054. Count Shadow Pairs I — Medium
// https://leetcode.com/problems/count-shadow-pairs-i/
// Submission 2209363395 — Accepted, Go
//
// My thinking: same idea as the Python version — for a pair (i, j)
// with nums[i] < nums[j] to be a shadow pair, no value strictly
// between nums[i] and nums[j] may appear between them. I keep a
// strictly increasing stack of distinct values with their counts,
// plus `total`, the number of elements in the stack. For each x I pop
// every stack value greater than x (they can never be the left end of
// a future pair, since x is smaller and sits between them and anything
// later). If x equals the stack top, it pairs with every smaller
// element in the stack (total minus that value's own count); otherwise
// it pairs with every element in the stack. Then x joins the stack.
func shadowPairs(nums []int) int64 {
    type pair struct {
        val int
        cnt int64
    }
    stack := []pair{}
    var total int64 = 0
    var ans int64 = 0
    for _, x := range nums {
        for len(stack) > 0 && stack[len(stack)-1].val > x {
            total -= stack[len(stack)-1].cnt
            stack = stack[:len(stack)-1]
        }
        if len(stack) > 0 && stack[len(stack)-1].val == x {
            ans += total - stack[len(stack)-1].cnt
            stack[len(stack)-1].cnt++
            total++
        } else {
            ans += total
            stack = append(stack, pair{x, 1})
            total++
        }
    }
    return ans
}

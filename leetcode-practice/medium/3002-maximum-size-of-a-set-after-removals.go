// LeetCode 3002. Maximum Size of a Set After Removals — Medium
// https://leetcode.com/problems/maximum-size-of-a-set-after-removals/
// Submission 2206290955 — Accepted, Go
//
// My thinking: same idea as the Python version — only distinct
// values matter, so I work with the two sets. Values in exactly one
// set are the most useful to keep, but I can keep at most n / 2 of
// each side's exclusive values because each array must lose exactly
// n / 2 elements. After keeping as many exclusives as allowed, the
// remaining slots are filled with shared values, which count once
// each no matter which array they come from.
func maximumSetSize(nums1 []int, nums2 []int) int {
    s1 := make(map[int]bool)
    s2 := make(map[int]bool)
    for _, v := range nums1 { s1[v] = true }
    for _, v := range nums2 { s2[v] = true }
    a := 0
    b := 0
    c := 0
    for k := range s1 { if s2[k] { c++ } else { a++ } }
    for k := range s2 { if !s1[k] { b++ } }
    n := len(nums1)
    x := a
    if x > n/2 { x = n / 2 }
    y := b
    if y > n/2 { y = n / 2 }
    rem := n - x - y
    if c < rem { rem = c }
    return x + y + rem
}

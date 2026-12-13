// LeetCode 3987. Minimum Total Cost to Process All Elements — Medium
// https://leetcode.com/problems/minimum-total-cost-to-process-all-elements/
// Submission 2209151384 — Accepted, Go
//
// My thinking: the balance starts at k and I walk through the
// numbers in order: whenever the balance is below the next number
// I must buy operations, each one adding k to the balance, and I
// buy exactly as many as needed — buying more can never help,
// because operations only get more expensive later (the i-th
// operation costs i). After paying, the balance drops by the
// number itself. Once I know the total number of operations T, the
// total cost is just 1 + 2 + ... + T, taken modulo 1e9 + 7. The
// division by 2 under the modulus uses the inverse of 2.
func minimumCost(nums []int, k int) int {
    const mod int64 = 1000000007
    res := int64(k)
    var opsTotal int64
    kk := int64(k)
    for _, v := range nums {
        x := int64(v)
        if res < x {
            ops := (x - res + kk - 1) / kk
            opsTotal += ops
            res += ops * kk
        }
        res -= x
    }
    a := opsTotal % mod
    b := (opsTotal + 1) % mod
    return int(a * b % mod * 500000004 % mod)
}

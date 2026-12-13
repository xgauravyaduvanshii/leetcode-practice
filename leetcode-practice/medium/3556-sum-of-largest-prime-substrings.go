// LeetCode 3556. Sum of Largest Prime Substrings — Medium
// https://leetcode.com/problems/sum-of-largest-prime-substrings/
// Submission 2207711768 — Accepted, Go (957/957)
//
// My thinking: same idea as the Python version — the string is at
// most 10 characters long, so there are only 55 substrings and I
// can just enumerate them all. I build each substring's value
// digit by digit (leading zeros vanish on their own, since
// 0 * 10 + digit never keeps them) and keep the distinct values
// that are prime, tested by trial division up to the square root.
// The answer is the sum of the three largest primes found, or of
// all of them when fewer than three exist. Values use int64
// throughout, since a 10-digit substring can exceed 32 bits.
func isPrime(x int64) bool {
    if x < 2 {
        return false
    }
    if x%2 == 0 {
        return x == 2
    }
    for d := int64(3); d*d <= x; d += 2 {
        if x%d == 0 {
            return false
        }
    }
    return true
}

func sumOfLargestPrimes(s string) int64 {
    primes := map[int64]bool{}
    n := len(s)
    for i := 0; i < n; i++ {
        var v int64
        for j := i; j < n; j++ {
            v = v*10 + int64(s[j]-'0')
            if isPrime(v) {
                primes[v] = true
            }
        }
    }
    list := make([]int64, 0, len(primes))
    for p := range primes {
        list = append(list, p)
    }
    sort.Slice(list, func(a, b int) bool { return list[a] > list[b] })
    var ans int64
    for i := 0; i < len(list) && i < 3; i++ {
        ans += list[i]
    }
    return ans
}

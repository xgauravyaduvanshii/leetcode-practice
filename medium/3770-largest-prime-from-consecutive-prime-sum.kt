// LeetCode 3770. Largest Prime from Consecutive Prime Sum — Medium
// https://leetcode.com/problems/largest-prime-from-consecutive-prime-sum/
// Submission 2208431880 — Accepted, Kotlin (1124/1124)
//
// My thinking: the sums I care about are the running totals of the
// primes starting from 2, so I sieve up to n once and then walk the
// primes in order, adding each to a running total. I stop as soon as
// the total passes n, and every time the total itself is prime I
// remember it — since the totals only grow, the last one remembered
// is the largest prime that is a consecutive-prime sum from 2.
class Solution {
    fun largestPrime(n: Int): Int {
        val isPrime = BooleanArray(n + 1) { true }
        if (n >= 0) {
            isPrime[0] = false
        }
        if (n >= 1) {
            isPrime[1] = false
        }
        var i = 2
        while (i * i <= n) {
            if (isPrime[i]) {
                var j = i * i
                while (j <= n) {
                    isPrime[j] = false
                    j += i
                }
            }
            i++
        }
        var total = 0
        var answer = 0
        for (p in 2..n) {
            if (isPrime[p]) {
                total += p
                if (total > n) {
                    break
                }
                if (isPrime[total]) {
                    answer = total
                }
            }
        }
        return answer
    }
}

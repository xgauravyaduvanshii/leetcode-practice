// LeetCode 3918. Sum of Primes Between Number and Its Reverse — Medium
// https://leetcode.com/problems/sum-of-primes-between-number-and-its-reverse/
// Submission 2208899183 — Accepted, Java (1000/1000 testcases)
//
// My thinking: same idea as the Python version — I reverse the digits
// of n and take the inclusive range between n and its reverse, then
// add up every prime inside it. A number is prime when it is at
// least 2 and no divisor up to its square root divides it, so I test
// each candidate by trial division, skipping even divisors after 2.
// With n at most 1000 the range holds at most 1000 numbers and each
// test costs only a few divisions.
class Solution {
    public int sumOfPrimesInRange(int n) {
        int r = 0, t = n;
        while (t > 0) {
            r = r * 10 + t % 10;
            t /= 10;
        }
        int lo = Math.min(n, r), hi = Math.max(n, r);
        int total = 0;
        for (int x = lo; x <= hi; x++) {
            if (isPrime(x)) total += x;
        }
        return total;
    }

    private boolean isPrime(int x) {
        if (x < 2) return false;
        if (x % 2 == 0) return x == 2;
        for (int d = 3; d * d <= x; d += 2) {
            if (x % d == 0) return false;
        }
        return true;
    }
}

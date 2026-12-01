// LeetCode 3377. Digit Operations to Make Two Integers Equal — Medium
// https://leetcode.com/problems/digit-operations-to-make-two-integers-equal/
// Submission 2207268435 — Accepted, C# (573/573)
//
// My thinking:
// Same idea as the Python version. Every step changes one digit by 1,
// and the cost of a whole walk is the sum of every value n takes along
// it, including the start and the end. That is exactly a shortest-path
// problem on the graph of d-digit numbers, where moving into a neighbour
// v costs v — so I run Dijkstra from n with distance[n] = n. A number
// can never be prime (not even the start or the end, and n and m
// themselves are checked first), and a walk must keep the same number
// of digits, so the first digit may never become 0: leading zeroes are
// not allowed, which the judge enforces. If m is unreachable the
// answer is -1.
using System;
using System.Collections.Generic;

public class Solution {
    public int MinOperations(int n, int m) {
        int digits = n.ToString().Length;
        int limit = 1;
        for (int i = 0; i < digits; i++) limit *= 10;

        // Sieve up to the largest d-digit number.
        bool[] isPrime = new bool[limit];
        for (int i = 2; i < limit; i++) isPrime[i] = true;
        for (int p = 2; p * p < limit; p++) {
            if (!isPrime[p]) continue;
            for (int q = p * p; q < limit; q += p) isPrime[q] = false;
        }
        if (isPrime[n] || isPrime[m]) return -1;

        const long INF = long.MaxValue;
        long[] dist = new long[limit];
        Array.Fill(dist, INF);
        dist[n] = n;
        var heap = new PriorityQueue<int, long>();
        heap.Enqueue(n, n);
        while (heap.Count > 0) {
            int x = heap.Dequeue();
            long cost = dist[x];
            if (x == m) return (int)cost;
            string s = x.ToString();
            for (int i = 0; i < s.Length; i++) {
                int d = s[i] - '0';
                foreach (int nd in new[] { d - 1, d + 1 }) {
                    // Digits stay in 0..9, and the first digit may never
                    // become 0, or the number would lose a digit.
                    if (nd < 0 || nd > 9 || (i == 0 && nd == 0)) continue;
                    int y = int.Parse(s.Substring(0, i) + nd + s.Substring(i + 1));
                    if (isPrime[y]) continue;
                    if (dist[y] > cost + y) {
                        dist[y] = cost + y;
                        heap.Enqueue(y, dist[y]);
                    }
                }
            }
        }
        return -1;
    }
}

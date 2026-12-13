// LeetCode 3100. Water Bottles II — Medium
// https://leetcode.com/problems/water-bottles-ii/
// Submission 2206655374 — Accepted, C#
//
// My thinking: same idea as the Python version — drink what we
// start with, then keep exchanging while affordable: each exchange
// costs the current price in empties, returns one full bottle,
// and raises the price by one, so the loop is forced.

public class Solution {
    public int MaxBottlesDrunk(int numBottles, int numExchange) {
        int drunk = numBottles;
        int empty = numBottles;
        int ex = numExchange;
        while (empty >= ex) {
            empty -= ex;
            drunk++;
            empty++;
            ex++;
        }
        return drunk;
    }
}

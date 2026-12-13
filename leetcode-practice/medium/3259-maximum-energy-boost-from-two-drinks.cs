// 3259. Maximum Energy Boost From Two Drinks (Medium)
// https://leetcode.com/problems/maximum-energy-boost-from-two-drinks/
// Submission 2206962916 -- Accepted, C#

public class Solution {
    public long MaxEnergyBoost(int[] energyDrinkA, int[] energyDrinkB) {
        // My thinking:
        // Same rolling DP as the Python version: keep the best totals ending
        // with each drink for the last two hours. Staying adds this hour's
        // boost; switching costs an hour, so it can only come from the other
        // drink two hours back. Totals can reach n * 10^5, so use long.
        long da = energyDrinkA[0];
        long db = energyDrinkB[0];
        long daPrev = da, dbPrev = db;
        da = energyDrinkA[0] + energyDrinkA[1];
        db = energyDrinkB[0] + energyDrinkB[1];
        for (int i = 2; i < energyDrinkA.Length; i++) {
            long ndA = energyDrinkA[i] + Math.Max(da, dbPrev);
            long ndB = energyDrinkB[i] + Math.Max(db, daPrev);
            daPrev = da;
            dbPrev = db;
            da = ndA;
            db = ndB;
        }
        return Math.Max(da, db);
    }
}

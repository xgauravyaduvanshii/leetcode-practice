// LeetCode 3899. Angles of a Triangle — Medium
// https://leetcode.com/problems/angles-of-a-triangle/
// Submission 2208883541 — Accepted, C++ (918/918 testcases)
//
// My thinking: first I sort the sides, so the triangle inequality
// only needs one check — the two shorter sides added together must
// beat the longest side, otherwise no triangle with positive area
// exists and the answer is empty. When a triangle does exist, each
// angle comes from the law of cosines: the angle opposite a side uses
// the other two sides, cos(angle) = (b^2 + c^2 - a^2) / (2bc). I
// clamp that cosine into [-1, 1] so floating-point rounding near a
// right angle can never push acos out of range, convert each angle to
// degrees, and sort the three angles ascending before returning them.
#include <algorithm>
#include <cmath>
#include <vector>

class Solution {
public:
    vector<double> internalAngles(vector<int>& sides) {
        sort(sides.begin(), sides.end());
        double a = sides[0], b = sides[1], c = sides[2];
        if (a + b <= c) {
            return {};
        }
        auto angle = [](double opposite, double s1, double s2) {
            double cosValue = (s1 * s1 + s2 * s2 - opposite * opposite) / (2 * s1 * s2);
            cosValue = max(-1.0, min(1.0, cosValue));
            return acos(cosValue) * 180.0 / M_PI;
        };
        vector<double> ans = {angle(a, b, c), angle(b, a, c), angle(c, a, b)};
        sort(ans.begin(), ans.end());
        return ans;
    }
};

// LeetCode 3723. Maximize Sum of Squares of Digits — Medium
// https://leetcode.com/problems/maximize-sum-of-squares-of-digits/
// Submission 2208200170 — Accepted, C++ (1000/1000)
//
// My thinking: same idea as the Python version — I need
// num digits summing to sum, and I want the largest
// possible sum of their squares, and among those the
// largest number. A good integer exists only when
// 1 <= sum <= 9 * num, otherwise I return "". For a fixed
// digit sum, the sum of squares is maximized by the most
// unequal distribution: making one digit as large as
// possible (up to 9) before moving to the next, because
// moving 1 from a smaller digit to a larger one increases
// a^2 + b^2 whenever a > b. So I fill the digits left to
// right with as many 9s as possible — each digit is the
// smaller of 9 and the remaining sum — then the remainder,
// then zeros. That descending order is also the largest
// number among all maximum-score ones. O(num) time and
// space.
class Solution {
public:
    string maxSumOfSquares(int num, int sum) {
        if (sum < 1 || sum > 9 * num) {
            return "";
        }
        string answer;
        int remaining = sum;
        for (int i = 0; i < num; i++) {
            int digit = min(9, remaining);
            answer += static_cast<char>('0' + digit);
            remaining -= digit;
        }
        return answer;
    }
};

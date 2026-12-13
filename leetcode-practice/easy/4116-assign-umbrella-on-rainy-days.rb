# LeetCode 4116. Assign Umbrella on Rainy Days — Easy
# https://leetcode.com/problems/assign-umbrella-on-rainy-days/
# Submission 2209667098 — Accepted, Ruby (999/999 testcases)
#
# My thinking: same idea as the Python version — Alice needs the
# umbrella only when today and tomorrow both rain, Bob needs it on
# every rainy day. When both need it, the one with fewer umbrellas
# so far gets it (Alice on a tie); when only Bob needs it he gets
# it; otherwise nobody does. One pass keeps both counts.
# @param {Integer[]} rain
# @return {String[]}
def assign_umbrella(rain)
    answer = []
    alice = 0
    bob = 0
    rain.each_with_index do |day, i|
        alice_needs = day == 1 && i + 1 < rain.length && rain[i + 1] == 1
        bob_needs = day == 1
        if alice_needs && bob_needs
            if alice <= bob
                answer << "Alice"
                alice += 1
            else
                answer << "Bob"
                bob += 1
            end
        elsif bob_needs
            answer << "Bob"
            bob += 1
        else
            answer << "None"
        end
    end
    answer
end

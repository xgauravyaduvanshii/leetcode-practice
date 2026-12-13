// LeetCode 4130. Time Needed to Receive Candy — Medium
// https://leetcode.com/problems/time-needed-to-receive-candy/
// Submission 2211118529 — Accepted, Go (985/985 testcases)
//
// My thinking: candy is handed out in 5-minute rounds. In each round
// the children take up to 8 candies and the adults up to 4, and any
// capacity one side leaves unused can be filled by the other side. I
// simulate round by round, subtracting what each side took, until every
// child has received candy; each round adds 5 minutes to the answer.
func candyDistribution(numAdults int, numChildren int) int {
    adults := numAdults
    children := numChildren + 1
    time := 0
    for {
        childTake := 8
        if children < childTake {
            childTake = children
        }
        adultTake := 4
        if adults < adultTake {
            adultTake = adults
        }
        childUnused := 8 - childTake
        adultUnused := 4 - adultTake
        if add := adultUnused; add > 0 {
            if children-childTake < add {
                add = children - childTake
            }
            childTake += add
        }
        if add := childUnused; add > 0 {
            if adults-adultTake < add {
                add = adults - adultTake
            }
            adultTake += add
        }
        children -= childTake
        adults -= adultTake
        if children == 0 {
            return time
        }
        time += 5
    }
}
